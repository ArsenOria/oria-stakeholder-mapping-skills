# Workflow preview

Install Pillow and run these commands from the repository root.

```sh
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --out assets/features
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --social assets/social-preview.png
```

The preview moves from the original role assessments to an illustrated power–interest grid. The four confirmed placements and the unplaced role come from the supplied fixture. The README builder records hashes for the scene, renderer, GIF, and social preview in `preview-receipt.json`. [Stakeholder map](../../examples/portal-map.md) · [Engagement brief](../../examples/portal-brief.md)

See the [asset notes](../../assets/README.md) for image provenance.
