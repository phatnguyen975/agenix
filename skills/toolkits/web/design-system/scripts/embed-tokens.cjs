#!/usr/bin/env node
/**
 * Print a trusted token stylesheet for embedding in standalone HTML.
 * Preserve theme scopes, dependencies and cascade order.
 */
const fs = require("node:fs");
const { parseArgs } = require("node:util");

try {
  const { values } = parseArgs({
    options: {
      css: { type: "string" },
      style: { type: "boolean" },
      help: { type: "boolean", short: "h" },
    },
  });
  if (values.help) {
    console.log("Usage: node embed-tokens.cjs --css <file> [--style]");
  } else {
    if (!values.css) throw new Error("--css is required");
    const css = fs.readFileSync(values.css, "utf8");
    if (values.style && /<\/style\b/i.test(css)) {
      throw new Error(
        "Cannot embed a stylesheet containing a closing style tag",
      );
    }
    process.stdout.write(values.style ? `<style>\n${css}\n</style>\n` : css);
  }
} catch (error) {
  console.error(
    "Error:",
    error instanceof Error ? error.message : String(error),
  );
  process.exitCode = 1;
}
