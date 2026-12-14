# READINGROOM — Claude Code Rules

## Deployment Rule (mandatory)

After every code change or update, you MUST:
1. `git add` the changed files
2. `git commit` with a descriptive message
3. `git push origin main`
4. `npm run build && vercel --prod` to deploy to production

Never leave changes uncommitted or undeployed. Every update ships.
