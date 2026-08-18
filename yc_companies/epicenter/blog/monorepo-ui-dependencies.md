# The Monorepo UI Package Dependency Trap - Epicenter

**URL:** https://epicenter.so/blog/monorepo-ui-dependencies/
**Description:** Why your apps are installing the same dependencies as your UI package, and how to fix it

---

## The Monorepo UI Package Dependency Trap

### The Problem

When you structure a UI package like this:

{
  "name": "@epicenter/ui",
  "devDependencies": {
    "bits-ui": "catalog:",
    "@lucide/svelte": "^0.525.0",
    "clsx": "catalog:",
    "tailwind-merge": "catalog:"
  }
}

Those packages are only installed when developing the UI package itself. Apps that consume @epicenter/ui don’t get them.

So every app ends up looking like this:

{
  "name": "my-app",
  "dependencies": {
    "@epicenter/ui": "workspace:*",
    "bits-ui": "catalog:",      // Duplicate!
    "@lucide/svelte": "^0.525.0" // Duplicate!
  }
}

### The Fix

Move runtime dependencies to dependencies in your UI package:

{
  "name": "@epicenter/ui",
  "dependencies": {
    "bits-ui": "catalog:",
    "@lucide/svelte": "^0.525.0",
    "clsx": "catalog:",
    "tailwind-merge": "catalog:"
  },
  "devDependencies": {
    // Only build tools and types here
    "typescript": "^5.7.3",
    "svelte-check": "catalog:"
  }
}

Now your apps can be cleaner:

{
  "name": "my-app",
  "dependencies": {
    "@epicenter/ui": "workspace:*"
    // That's it! UI deps come along automatically
  }
}

### The Lesson

In monorepo UI packages, ask yourself: “Does the consuming app need this at runtime?”

If yes → dependencies
If no → devDependencies

Common runtime dependencies for UI packages:

Component libraries (bits-ui, radix-ui)
Icon libraries (@lucide/svelte)
Runtime utilities (clsx, tailwind-merge)
Styling tools used at runtime (tailwind-variants)

Common dev dependencies:

Type definitions (@types/*)
Build tools (vite, rollup)
Linters and formatters
Testing libraries
