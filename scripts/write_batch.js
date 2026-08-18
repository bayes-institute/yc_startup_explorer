const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');

// Canonical runner for the historical write_batch scripts.
// The archived files contain the batch-specific memo content; this runner
// preserves that content while providing one entry point.
const archive = path.resolve(__dirname, '..', 'archive_stale', 'scripts');
const files = fs.readdirSync(archive)
  .filter(name => /^write_batch(?:\d+|_[\w-]+)\.js$/.test(name))
  .sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));

for (const file of files) {
  console.log(`Running ${file}`);
  const result = spawnSync(process.execPath, [path.join(archive, file)], { stdio: 'inherit' });
  if (result.status !== 0) process.exit(result.status ?? 1);
}
