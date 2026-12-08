# Deploy guide

Releases are deployed manually:

1. Render the configs: `scripts/dev/render_preview.py --apply`.
2. Copy them to the targets: `scp configs/* netctl@switch:/etc/netctl/`.
3. Tag and push: `git tag "v$(cat VERSION)" && git push --tags`.

Switches pick the configs up on their next poll (about five minutes).