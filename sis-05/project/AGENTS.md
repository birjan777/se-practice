# Smart Campus

## Purpose and architecture
Check one fictional room for a single day. Never reserve or persist bookings.
src/main.tsx mounts App.tsx. contract.ts converts form inputs into minutes.
booking.ts owns priority and interval comparisons. roomAvailability.ts and
explain.ts are retained compatibility interfaces, outside the live form.

## Setup and safe commands
Use Node 24 and npm 11. Install the reviewed lockfile in a disposable copy
with npm ci --ignore-scripts --no-audit. From that copy run:
- ./node_modules/.bin/vitest run
- ./node_modules/.bin/tsc --noEmit
- npm run build
- npm run dev -- --host 127.0.0.1 (interactive local review only)

## Coding conventions and test expectations
Use typed pure functions. Keep UI text out of booking.ts. Preserve strict
endpoint comparisons and validation priority. Add a failing regression test
first. Run the full suite, type check and build. Report failures verbatim.
Check desktop and narrow screens for UI changes.

## Forbidden actions
Never commit secrets or personal data. Never deploy to production.
Never run destructive commands. Never change dependencies without human review.
Do not publish the app, add authentication or connect a database.
Work on an isolated branch. Stop on unexpected changes. Human approval of
the diff and test evidence is required before merge.
