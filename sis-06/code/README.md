# Equipment desk
Run these from the sis-06 folder. Node.js is needed only for the command-line entry point and tests.
The form opens locally on macOS. On other operating systems open code/index.html in your browser.
No third-party packages, build or installation are required.

```sh
open code/index.html
node code/check.cjs 2 open
node tests/run.cjs
node tests/handlers.cjs
```
