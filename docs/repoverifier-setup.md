# RepoVerifier — Solo SaaS MVP Stack Setup

RepoVerifier is built using the Solo SaaS MVP Stack.
The stack includes gstack for development workflow,
ECC for agent harness, and andrej-karpathy-skills 
for coding behavior.

To deploy repoverifier.dev:
1. Install gstack globally using git clone
2. Install ECC plugin inside Claude Code
3. Install andrej-karpathy-skills plugin
4. Create a Railway project with PostgreSQL
5. Configure Resend for transactional email
6. Set up Cloudflare DNS
7. Use /plan-eng-review before writing any code
8. Use /feature-dev to build
9. Use /review and /qa before deploying
10. Push to GitHub — Railway auto-deploys

The site runs on Node.js, Express, EJS, and PostgreSQL.
Deployed on Railway with Cloudflare DNS.
