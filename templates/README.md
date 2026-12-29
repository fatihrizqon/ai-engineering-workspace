# Start a separate application

In an authorized empty parent directory with a supported Node LTS and npm, run the following for one new project. Review the resolved versions and commit its lockfile. Copy only the chosen recipe files from this workspace.

```sh
npx create-next-app@latest my-app --ts --tailwind --eslint --app --src-dir --use-npm
cd my-app
npm install server-only
```

Use src/app for layouts, pages and route handlers, src/components for shared accessible controls, src/server for server-only services and tests for acceptance fixtures. Import 'server-only' in credential-bearing modules. Define environment names in .env.example with empty values and set secrets locally in ignored .env.local or a deployment secret store. Validate required keys at startup.

Choose supabase or postgres, then optionally ai. Run npm run dev and test the chosen journey. Before staging run npm run lint, npx tsc --noEmit, project tests and npm run build. From a fresh clone use npm ci. For container hosting build standalone Next.js output in a pinned Node builder, copy standalone, static and public assets into a non-root runtime image and run node server.js. Inject runtime secrets outside the image. Verify health and SIGTERM draining.
