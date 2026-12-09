#!/bin/bash
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
first=''
second=''
finish() {
  if [[ -n "$first" ]]; then kill "$first" 2>/dev/null || true; fi
  if [[ -n "$second" ]]; then kill "$second" 2>/dev/null || true; fi
  rm -rf "$work"
}
trap finish EXIT
cp -R "$root/web/final" "$work/final"
cp -R "$root/web/original" "$work/original"
(cd "$work/final" && npm ci --prefer-offline --no-audit --no-fund)
ln -s "$work/final/node_modules" "$work/original/node_modules"
runtime="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules"
if [[ "${1:-}" != "--preview" && ! -d "$runtime/playwright-core" ]]; then
  npm install --prefix "$work/driver" --no-audit --no-fund playwright-core
  runtime="$work/driver/node_modules"
fi
(cd "$work/original" && exec node node_modules/vite/bin/vite.js --host 127.0.0.1 --port 5193 --strictPort) >"$work/first.log" 2>&1 &
first=$!
(cd "$work/final" && exec node node_modules/vite/bin/vite.js --host 127.0.0.1 --port 5194 --strictPort) >"$work/second.log" 2>&1 &
second=$!
for port in 5193 5194; do
  for attempt in {1..100}; do
    if curl -fsS "http://127.0.0.1:$port" >/dev/null 2>&1; then break; fi
    sleep 0.1
  done
done
if ! kill -0 "$first" "$second" 2>/dev/null; then cat "$work/first.log" "$work/second.log"; exit 1; fi
if [[ "${1:-}" = "--preview" ]]; then
  echo "Original: http://127.0.0.1:5193"
  echo "Final:    http://127.0.0.1:5194"
  echo "Keep this terminal open. Press Ctrl+C to stop."
  wait
  exit
fi
NODE_PATH="$runtime" node "$root/tests/browser_cases.cjs" http://127.0.0.1:5193 http://127.0.0.1:5194
PYTHONDONTWRITEBYTECODE=1 python3 "$root/tests/record_browser_results.py"
