#!/usr/bin/env node
/**
 * Generate CSS variables from design tokens JSON
 *
 * Usage:
 *   node generate-tokens.cjs --config <input.json> -o <output.css>
 *   node generate-tokens.cjs --config <input.json> --format tailwind
 */

const fs = require("fs");
const path = require("path");

const { parseArgs } = require("node:util");

function parseOptions() {
  const { values } = parseArgs({
    options: {
      config: { type: "string", short: "c" },
      output: { type: "string", short: "o" },
      format: { type: "string", short: "f", default: "css" },
      help: { type: "boolean", short: "h" },
    },
  });
  if (values.help) {
    console.log(
      "Usage: node generate-tokens.cjs --config <json> [--output <file>] [--format css|tailwind]",
    );
    process.exit(0);
  }
  return values;
}

/** @typedef {Record<string, unknown>} Group */
/** @typedef {Record<string, string | number>} Variables */

/** @param {unknown} value
 * @returns {value is Group}
 */
function isGroup(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

/**
 * @param {unknown} value
 * @param {Group} tokens
 * @returns {string | number}
 * Resolve token references like {primitive.color.blue.600}
 */
function resolveReference(value, tokens) {
  const seen = new Set();
  while (typeof value === "string" && value.startsWith("{")) {
    if (!/^\{[\w-]+(?:\.[\w-]+)*\}$/.test(value)) {
      throw new Error("Invalid token reference: " + value);
    }
    if (seen.has(value)) throw new Error("Circular token reference: " + value);
    seen.add(value);
    /** @type {unknown} */
    let target = tokens;
    for (const key of value.slice(1, -1).split(".")) {
      if (!isGroup(target) || !Object.hasOwn(target, key)) {
        throw new Error("Missing token: " + value);
      }
      target = target[key];
    }
    if (!isGroup(target) || target.$value === undefined)
      throw new Error("Expected a token: " + value);
    value = target.$value;
  }

  if (
    typeof value !== "string" &&
    !(typeof value === "number" && Number.isFinite(value))
  ) {
    throw new Error("Expected a CSS string or finite number");
  }
  return value;
}

/**
 * @param {string[]} path
 */
function toCssVarName(path) {
  return "--" + path.join("-");
}

/**
 * @param {unknown} obj
 * @param {Group} tokens
 * @param {string[]} prefix
 * @param {Variables} result
 * @returns {Variables}
 */
function flattenTokens(obj, tokens, prefix = [], result = {}) {
  if (!isGroup(obj) || Object.hasOwn(obj, "$value")) {
    throw new Error("Expected token group: " + prefix.join("."));
  }
  for (const [key, value] of Object.entries(obj)) {
    if (key.startsWith("$")) continue;
    if (!/^[\w-]+$/.test(key) || key === "__proto__") {
      throw new Error("Invalid token key: " + key);
    }
    const currentPath = [...prefix, key];

    if (isGroup(value)) {
      if (value.$value !== undefined) {
        // This is a token
        const cssVar = toCssVarName(currentPath);
        const resolvedValue = resolveReference(value.$value, tokens);
        if (Object.hasOwn(result, cssVar))
          throw new Error("Duplicate CSS property: " + cssVar);
        result[cssVar] = resolvedValue;
      } else {
        // Recurse into nested object
        flattenTokens(value, tokens, currentPath, result);
      }
    } else {
      throw new Error("Expected a token definition: " + currentPath.join("."));
    }
  }

  return result;
}

// A theme replaces individual token definitions and inherits sibling tokens.
/**
 * @param {unknown} base
 * @param {unknown} overrides
 * @returns {Group}
 */
function overlayTokens(base, overrides) {
  if (!isGroup(base) || !isGroup(overrides))
    throw new Error("Invalid theme group");
  const merged = { ...base };
  for (const [key, value] of Object.entries(overrides)) {
    if (key.startsWith("$")) continue;
    const previous = base[key];
    if (
      !Object.hasOwn(base, key) ||
      !isGroup(previous) ||
      !isGroup(value) ||
      Object.hasOwn(value, "$value") !== Object.hasOwn(previous, "$value")
    ) {
      throw new Error("Unknown or incompatible dark override: " + key);
    }
    merged[key] = Object.hasOwn(value, "$value")
      ? value
      : overlayTokens(previous, value);
  }
  return merged;
}

/**
 * @param {Group} tokens
 */
function generateCSS(tokens) {
  const primitive = flattenTokens(tokens.primitive ?? {}, tokens, [
    "primitive",
  ]);
  const semantic = flattenTokens(tokens.semantic ?? {}, tokens, []);
  const component = flattenTokens(tokens.component ?? {}, tokens);
  const names = [
    ...Object.keys(primitive),
    ...Object.keys(semantic),
    ...Object.keys(component),
  ];
  if (!names.length) throw new Error("No tokens to generate");
  if (new Set(names).size !== names.length)
    throw new Error("Duplicate CSS property across layers");

  let css = `/* Design Tokens - Auto-generated */
/* Edit the source tokens and regenerate. */

/* === PRIMITIVES === */
:root {
${Object.entries(primitive)
  .map(([k, v]) => `  ${k}: ${v};`)
  .join("\n")}
}

/* === SEMANTIC === */
:root {
${Object.entries(semantic)
  .map(([k, v]) => `  ${k}: ${v};`)
  .join("\n")}
}

/* === COMPONENTS === */
:root {
${Object.entries(component)
  .map(([k, v]) => `  ${k}: ${v};`)
  .join("\n")}
}
`;

  if (tokens.dark !== undefined) {
    if (
      !isGroup(tokens.dark) ||
      Object.keys(tokens.dark).some(
        (key) => key !== "semantic" && !key.startsWith("$"),
      )
    ) {
      throw new Error("Only dark.semantic overrides are supported");
    }
    const darkTokens = {
      ...tokens,
      semantic: overlayTokens(tokens.semantic, tokens.dark.semantic),
    };
    /** @type {Variables} */
    const darkValues = {};
    const lightValues = { ...semantic, ...component };
    // Aliases are emitted as literals. Re-resolve them against the themed
    // definitions so the same .dark rule also works on a nested container.
    const themed = flattenTokens(darkTokens.semantic, darkTokens);
    flattenTokens(tokens.component ?? {}, darkTokens, [], themed);
    for (const [name, value] of Object.entries(themed)) {
      if (value !== lightValues[name]) darkValues[name] = value;
    }

    if (Object.keys(darkValues).length === 0) return css;
    css += `
/* === DARK MODE === */
.dark {
${Object.entries(darkValues)
  .map(([k, v]) => `  ${k}: ${v};`)
  .join("\n")}
}
`;
  }

  return css;
}

/**
 * @param {Group} tokens
 */
function generateTailwind(tokens) {
  const semantic = flattenTokens(tokens.semantic ?? {}, tokens, []);

  // Extract colors for Tailwind
  /** @type {Record<string,string>} */
  const colors = {};
  for (const key of Object.keys(semantic)) {
    if (key.startsWith("--color-")) {
      const name = key.slice("--color-".length);
      colors[name] = `var(${key})`;
    }
  }

  if (!Object.keys(colors).length)
    throw new Error("No semantic colors to export");
  return `// Tailwind color config - Auto-generated
// Use the exported colors under theme.extend.colors (Tailwind v3)

module.exports = {
  colors: ${JSON.stringify(colors, null, 2)}
};
`;
}

/**
 * Main
 */
function main() {
  const options = parseOptions();

  if (options.format !== "css" && options.format !== "tailwind")
    throw new Error("Invalid output format");
  if (!options.config) {
    console.error("Error: --config is required");
    process.exit(1);
  }

  // Resolve config path
  const configPath = path.resolve(process.cwd(), options.config);

  if (!fs.existsSync(configPath)) {
    console.error(`Error: Config file not found: ${configPath}`);
    process.exit(1);
  }

  // Read and parse tokens
  /** @type {unknown} */
  const tokens = JSON.parse(fs.readFileSync(configPath, "utf-8"));

  if (!isGroup(tokens)) throw new Error("Expected a token document");

  // Generate output
  const css = generateCSS(tokens);
  const output = options.format === "tailwind" ? generateTailwind(tokens) : css;

  // Write output
  if (options.output !== undefined) {
    const outputPath = path.resolve(process.cwd(), options.output);
    if (fs.existsSync(outputPath)) {
      const source = fs.statSync(configPath);
      const destination = fs.statSync(outputPath);
      if (source.dev === destination.dev && source.ino === destination.ino) {
        throw new Error("Output must differ from input");
      }
    }
    fs.mkdirSync(path.dirname(outputPath), { recursive: true });
    fs.writeFileSync(outputPath, output);
    console.log(`Generated: ${outputPath}`);
  } else {
    console.log(output);
  }
}

try {
  main();
} catch (error) {
  console.error(
    "Error:",
    error instanceof Error ? error.message : String(error),
  );
  process.exitCode = 1;
}
