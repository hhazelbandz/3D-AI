# 3DAI UI spec - Carbon Fiber / Crimson Red (Chicago Beats)
Source: owner's master UI instructions + 18 reference images (not stored in git; keep in a private folder/Release).
Workspaces: Studio, Generate, Model, Materials, Animate, Render, Marketplace, Settings.
Rules: crimson accents (no blue), carbon-fiber surfaces, shared project data, never fake features (label PLANNED / DEMO).

## Status of apps/web_studio (single-file, dependency-free WebGL 1)
| Workspace | Real today | Planned |
|---|---|---|
| Studio | GLB import, scene list, transforms, visibility, save project JSON | project browser, templates, asset browser |
| Generate | DEMO job (labelled, adds a sphere) | real text/image-to-3D provider (M3) |
| Model | wireframe view, mesh stats | sculpt, retopo, remesh, subdivision, component edit |
| Materials | metallic/roughness/tint/rim glow, 4 presets | texture maps, UV view, node editor, AI textures |
| Animate | turntable preview | keyframes, rigging, curves, export |
| Render | PNG capture at chosen size | HDRI, shadows, path tracing, queue, sequences |
| Marketplace | nothing (no catalog exists) | catalog, accounts, downloads |
| Settings | WebGL capability report | AI/Blender/Unreal/storage config |
Untested: all browsers and Windows 7/8/8.1. Not yet visually compared against the reference images.
