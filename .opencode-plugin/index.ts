import { readdir, readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { Plugin, Skill } from "@opencode/plugin";

const PLUGIN_ID = "agenix";
const SKILL_GROUPS = [
  "skills/capabilities",
  "skills/workflows",
  "skills/toolkits/web",
] as const;

const PACKAGE_ROOT = path.resolve(
  path.dirname(fileURLToPath(import.meta.url)),
  "..",
);

interface ParsedSkill {
  readonly name?: string;
  readonly description?: string;
  readonly autoinvoke: boolean;
  readonly content: string;
}

function unquote(value: string): string {
  const trimmed = value.trim();
  if (trimmed.startsWith('"') && trimmed.endsWith('"') && trimmed.length >= 2) {
    try {
      const parsed = JSON.parse(trimmed);
      if (typeof parsed === "string") return parsed;
    } catch {
      return trimmed.slice(1, -1);
    }
  }
  if (trimmed.startsWith("'") && trimmed.endsWith("'") && trimmed.length >= 2) {
    return trimmed.slice(1, -1).replace(/''/g, "'");
  }
  return trimmed;
}

function parseBool(value: string): boolean | undefined {
  const normalized = unquote(value).toLowerCase();
  if (normalized === "true") return true;
  if (normalized === "false") return false;
  return undefined;
}

function parseSkillMarkdown(raw: string): ParsedSkill {
  const normalized = raw.replace(/^\uFEFF/, "");
  const match = normalized.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
  if (!match) {
    return { autoinvoke: true, content: normalized.trimStart() };
  }

  const lines = match[1].split(/\r?\n/);
  const content = normalized.slice(match[0].length).trimStart();

  let name: string | undefined;
  let description: string | undefined;
  let disableModelInvocation: boolean | undefined;
  let explicitAutoinvoke: boolean | undefined;
  let inMetadata = false;

  for (let i = 0; i < lines.length; i += 1) {
    const line = lines[i];
    if (!line.trim() || line.trimStart().startsWith("#")) continue;

    if (inMetadata && /^[ \t]+/.test(line)) {
      const metaMatch = line.trim().match(/^([^:]+):\s*(.*)$/);
      if (metaMatch && metaMatch[1].trim() === "opencode/autoinvoke") {
        explicitAutoinvoke = parseBool(metaMatch[2]);
      }
      continue;
    }

    inMetadata = false;
    const keyMatch = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/);
    if (!keyMatch) continue;

    const key = keyMatch[1];
    const value = keyMatch[2].trim();

    if (key === "metadata" && value === "") {
      inMetadata = true;
      continue;
    }

    if (key === "name" && value) {
      name = unquote(value);
      continue;
    }

    if (key === "disable-model-invocation") {
      disableModelInvocation = parseBool(value);
      continue;
    }

    if (key === "description") {
      if (value === ">" || value === ">-" || value === "|" || value === "|-") {
        const block: string[] = [];
        while (
          i + 1 < lines.length &&
          (/^[ \t]+/.test(lines[i + 1]) || lines[i + 1].trim() === "")
        ) {
          i += 1;
          block.push(lines[i].trim());
        }
        const joined = value.startsWith("|")
          ? block.join("\n")
          : block.filter((part) => part.length > 0).join(" ");
        description = joined.trim() || undefined;
      } else if (value) {
        description = unquote(value);
      }
    }
  }

  const autoinvoke =
    explicitAutoinvoke !== undefined
      ? explicitAutoinvoke
      : disableModelInvocation === true
        ? false
        : true;

  return { name, description, autoinvoke, content };
}

async function loadBundledSkills(): Promise<Skill.Info[]> {
  const loaded: Skill.Info[] = [];
  const seen = new Set<string>();

  for (const group of SKILL_GROUPS) {
    const groupDir = path.join(PACKAGE_ROOT, group);
    const entries = await readdir(groupDir, { withFileTypes: true });
    entries.sort((a, b) => a.name.localeCompare(b.name));

    for (const entry of entries) {
      if (!entry.isDirectory()) continue;

      const skillPath = path.join(groupDir, entry.name, "SKILL.md");
      let raw: string;
      try {
        raw = await readFile(skillPath, "utf8");
      } catch (error) {
        if ((error as NodeJS.ErrnoException)?.code === "ENOENT") continue;
        throw error;
      }

      const parsed = parseSkillMarkdown(raw);
      const skillName = parsed.name || entry.name;
      const skillId = `${PLUGIN_ID}:${skillName}`;
      if (seen.has(skillId)) continue;
      seen.add(skillId);

      loaded.push({
        id: Skill.ID.make(skillId),
        name: Skill.Name.make(skillId),
        description: parsed.description,
        autoinvoke: parsed.autoinvoke,
        path: Skill.Info.fields.path.make(skillPath),
        content: parsed.content,
      });
    }
  }

  return loaded;
}

export default Plugin.define({
  id: PLUGIN_ID,
  async setup(ctx) {
    const bundled = await loadBundledSkills();

    const registration = await ctx.skill.transform((editor) => {
      for (const skill of bundled) {
        if (!editor.get(skill.id)) {
          editor.add(skill);
        }
      }
    });

    return () => registration.dispose();
  },
});
