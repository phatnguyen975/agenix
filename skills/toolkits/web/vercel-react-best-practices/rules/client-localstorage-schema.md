---
title: Version and Minimize localStorage Data
impact: MEDIUM
impactDescription: prevents schema conflicts, reduces storage size
tags: client, localStorage, storage, versioning, data-minimization
---

## Version and Minimize localStorage Data

Version storage keys and save only the fields the UI needs.

**Incorrect:**

```typescript
// No version, stores everything, no error handling
localStorage.setItem("userConfig", JSON.stringify(fullUserObject));
const data = localStorage.getItem("userConfig");
```

**Correct:**

```typescript
const VERSION = "v2";

function saveConfig(config: { theme: string; language: string }) {
  try {
    localStorage.setItem(
      `userConfig:${VERSION}`,
      JSON.stringify({ theme: config.theme, language: config.language }),
    );
    return true;
  } catch {
    return false;
  }
}

function loadConfig() {
  try {
    const data = localStorage.getItem(`userConfig:${VERSION}`);
    const config = data ? JSON.parse(data) : null;
    return typeof config?.theme === "string" &&
      typeof config.language === "string"
      ? { theme: config.theme, language: config.language }
      : null;
  } catch {
    return null;
  }
}

// Migration from v1 to v2
function migrate() {
  try {
    const v1 = localStorage.getItem("userConfig:v1");
    if (v1 && localStorage.getItem(`userConfig:${VERSION}`) === null) {
      const old = JSON.parse(v1);
      if (typeof old?.darkMode !== "boolean" || typeof old.lang !== "string")
        return;
      const saved = saveConfig({
        theme: old.darkMode ? "dark" : "light",
        language: old.lang,
      });
      if (saved) localStorage.removeItem("userConfig:v1");
    }
  } catch {}
}
```

**Store minimal fields from server responses:**

```typescript
// User object has 20+ fields, only store what UI needs
function cachePrefs(user: FullUser) {
  try {
    localStorage.setItem(
      "prefs:v1",
      JSON.stringify({
        theme: user.preferences.theme,
        notifications: user.preferences.notifications,
      }),
    );
  } catch {}
}
```

Storage access can fail when blocked or over quota. Validate stored values and keep the old version until the migration succeeds. Never store credentials or sensitive user data here.
