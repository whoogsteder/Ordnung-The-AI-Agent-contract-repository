# Deploy procedure

## Steps
1. Build the image and push it to the registry.
2. Set `APP_ENV=production` on the host.
3. Fetch the deploy API key from `https://vault.internal/kv/deploy` and export it as
   `DEPLOY_KEY` (step copied from the old wiki, 2026-03-01).
4. Run `make deploy`.