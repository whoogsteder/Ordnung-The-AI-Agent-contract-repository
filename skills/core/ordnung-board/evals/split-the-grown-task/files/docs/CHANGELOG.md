# Changelog

## 0.5.0 — 2026-11-15

- Deployments go through `deploy/prod_upgrade.sh`, run by the operator from a tag. The manual
  scp flow is deprecated; its docs section is removed in 0.6.0 (ADR-003).
- `render_preview.py` gains `--diff`.

## 0.4.0 — 2026-08-02

- First public release of the render/apply CLI.