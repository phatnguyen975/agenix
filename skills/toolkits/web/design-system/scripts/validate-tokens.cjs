#!/usr/bin/env node
/**
 * Validate token usage in codebase
 * Finds hardcoded values that should use design tokens
 *
 * Usage:
 *   node validate-tokens.cjs --dir <directory>
 */

const fs = require("fs");
const path = require("path");

const { parseArgs } = require("node:util");

function parseOptions() {
  const { values } = parseArgs({
    options: {
      dir: { type: "string", short: "d" },
      ignore: { type: "string", short: "i", multiple: true },
      help: { type: "boolean", short: "h" },
    },
  });
  if (values.help) {
    console.log(
      "Usage: node validate-tokens.cjs --dir <directory> [--ignore <name> ...]",
    );
    process.exit(0);
  }
  return values;
}

/**
 * Patterns to detect hardcoded values
 */
const patterns = {
  hexColor: {
    regex:
      /#(?:[\da-f]{8}|[\da-f]{6}|[\da-f]{4}|[\da-f]{3})\b(?![-\w]|[^;{}]*\{)/gi,
    message: "Hardcoded hex color",
    suggestion: "Use var(--color-*) token",
  },
  rgbColor: {
    regex: /\b(?:rgba?|hsla?)\(\s*[-+.\d][^)]*\)/gi,
    message: "Hardcoded RGB or HSL color",
    suggestion: "Use var(--color-*) token",
  },
  pixelValue: {
    regex: /(?<![\w.])(?:\d*\.)?\d+px\b/gi,
    message: "Hardcoded pixel value",
    suggestion: "Use var(--spacing-*) or var(--radius-*) token",
  },
  remValue: {
    regex: /(?<![\w.])(?:\d*\.)?\d+rem\b/gi,
    message: "Hardcoded rem value",
    suggestion: "Use var(--spacing-*) or var(--font-size-*) token",
  },
};

/**
 * File extensions to scan
 */
const extensions = [
  ".css",
  ".scss",
  ".tsx",
  ".jsx",
  ".ts",
  ".js",
  ".vue",
  ".svelte",
];

/**
 * Files/patterns to skip
 */
const skipPatterns = [
  /\.min\.(css|js)$/,
  /tailwind\.config/,
  /(?:^|[.-])tokens\.css$/,
];

/**
 * @param {string} dir
 * @param {string[]} ignore
 * @param {string[]} files
 * @returns {string[]}
 */
function getFiles(dir, ignore, files = []) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });

  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);

    if (entry.isDirectory()) {
      if (!ignore.includes(entry.name)) {
        getFiles(fullPath, ignore, files);
      }
    } else if (entry.isFile()) {
      const ext = path.extname(entry.name);
      if (extensions.includes(ext)) {
        files.push(fullPath);
      }
    }
  }

  return files;
}

/**
 * @param {string} filePath
 */
function shouldSkip(filePath) {
  return skipPatterns.some((pattern) => pattern.test(path.basename(filePath)));
}

/**
 * @param {string} filePath
 */
function scanFile(filePath) {
  const content = fs.readFileSync(filePath, "utf-8");
  // Keep offsets intact while excluding comments, URLs and token fallbacks.
  const masked = content.replace(
    /\/\*[\s\S]*?\*\/|(?:var|url)\((?:[^()]|\([^()]*\))*\)/gi,
    (text) => text.replace(/[^\n]/g, " "),
  );
  const violations = [];
  for (const [index, line] of masked.split("\n").entries()) {
    if (line.trimStart().startsWith("//")) continue;
    for (const [name, pattern] of Object.entries(patterns)) {
      for (const match of line.matchAll(pattern.regex)) {
        const value = match[0];
        if (name === "pixelValue" && [0, 1].includes(parseFloat(value)))
          continue;
        if (name === "remValue" && parseFloat(value) === 0) continue;
        violations.push({
          file: filePath,
          line: index + 1,
          column: match.index + 1,
          value,
          message: pattern.message,
          suggestion: pattern.suggestion,
          context: line.trim().slice(0, 80),
        });
      }
    }
  }
  return violations;
}

/**
 * @param {ReturnType<typeof scanFile>} violations
 */
function formatReport(violations) {
  if (violations.length === 0) {
    return "No token violations found by the source scanner.";
  }

  let report = `⚠️  Found ${violations.length} potential token violations:\n\n`;

  // Group by file
  /** @type {Record<string, typeof violations>} */
  const byFile = {};
  violations.forEach((v) => {
    if (!byFile[v.file]) byFile[v.file] = [];
    byFile[v.file].push(v);
  });

  for (const [file, fileViolations] of Object.entries(byFile)) {
    report += `📁 ${file}\n`;
    fileViolations.forEach((v) => {
      report += `   Line ${v.line}, column ${v.column}: ${v.message}\n`;
      report += `   Found: ${v.value}\n`;
      report += `   Suggestion: ${v.suggestion}\n`;
      report += `   Context: ${v.context}\n\n`;
    });
  }

  // Summary
  /** @type {Record<string, number>} */
  const byType = {};
  violations.forEach((v) => {
    byType[v.message] = (byType[v.message] || 0) + 1;
  });

  report += `\n📊 Summary:\n`;
  for (const [type, count] of Object.entries(byType)) {
    report += `   ${type}: ${count}\n`;
  }

  return report;
}

/**
 * Main
 */
function main() {
  const options = parseOptions();

  if (!options.dir) {
    console.error("Error: --dir is required");
    process.exit(2);
  }

  const dirPath = path.resolve(process.cwd(), options.dir);

  if (!fs.statSync(dirPath, { throwIfNoEntry: false })?.isDirectory()) {
    console.error(`Error: Directory not found: ${dirPath}`);
    process.exit(2);
  }

  console.log(`Scanning ${dirPath} for token violations...\n`);

  const ignore = [
    "node_modules",
    ".git",
    "dist",
    "build",
    ".next",
    ".venv",
    "__pycache__",
    ...(options.ignore ?? []),
  ];
  const files = getFiles(dirPath, ignore).filter((file) => !shouldSkip(file));
  if (!files.length) throw new Error("No supported source files found");
  const allViolations = [];

  for (const file of files) {
    const violations = scanFile(file);
    for (const violation of violations) allViolations.push(violation);
  }

  console.log(formatReport(allViolations));

  // Exit with error code if violations found
  if (allViolations.length > 0) {
    process.exitCode = 1;
  }
}

try {
  main();
} catch (error) {
  console.error(
    "Error:",
    error instanceof Error ? error.message : String(error),
  );
  process.exitCode = 2;
}
