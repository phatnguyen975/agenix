---
title: Cache Storage API Calls
impact: LOW-MEDIUM
impactDescription: reduces expensive I/O
tags: javascript, localStorage, storage, caching, performance
---

## Cache Storage API Calls

Browser storage reads are synchronous. Cache frequently read preferences only when you can invalidate stale entries. Run this code in the browser.

**Incorrect (reads storage on every call):**

```typescript
function getTheme() {
  return localStorage.getItem("theme") ?? "light";
}
// Called 10 times = 10 storage reads
```

**Correct (Map cache):**

```typescript
const storageCache = new Map<string, string | null>();

function getLocalStorage(key: string) {
  if (!storageCache.has(key)) {
    try {
      storageCache.set(key, localStorage.getItem(key));
    } catch {
      return null;
    }
  }
  return storageCache.get(key);
}

function setLocalStorage(key: string, value: string) {
  try {
    localStorage.setItem(key, value);
    storageCache.set(key, value);
    return true;
  } catch {
    return false;
  }
}
```

Update or invalidate entries on every same-tab write, removal, or clear. Listen for changes from other tabs. Avoid caching cookies that the server can change independently.

```typescript
window.addEventListener("storage", (e) => {
  if (e.storageArea !== localStorage) return;
  if (e.key === null) storageCache.clear();
  else storageCache.delete(e.key);
});

document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible") {
    storageCache.clear();
  }
});
```
