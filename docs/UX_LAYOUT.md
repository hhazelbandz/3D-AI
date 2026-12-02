# 3DAI Interface Design

## Visual direction
Premium dark production studio: charcoal workspace, restrained electric-blue/violet active states, subtle borders, compact professional typography. The 3D asset is the focus; avoid clutter and excessive neon.

## Desktop layout
### Top bar
3DAI logo, project name, save/sync status, undo, redo, viewport layout, help, compute status and Export.

### Left navigation rail
Home, Generate, Scene, Materials, Animate, Game Ready, Assets, History.

### Left contextual panel
- Generate: tabs for Text to 3D, Image to 3D, Multi-view and Texture; prompt; references; supported controls; Generate action and job status.
- Scene: hierarchy, search, visibility and lock.
- Materials: slots, texture maps, generation and assignment.
- Animate: rig, motion presets and timeline.
- Game Ready: validation, LOD, collision, scale, pivots, texture budgets and export profile.
- Assets: imported/generated library and filters.

### Center viewport
Large interactive 3D viewport, grid/floor toggle, orbit/pan/zoom/frame-selected, translate/rotate/scale gizmos, material/solid/wireframe modes, loading overlays and low-capability fallback.

### Right inspector
Tabs for Transform, Geometry, Materials, Object and Metadata. Numeric transforms. Advanced settings collapsed by default.

### Bottom drawer
Job Queue, Timeline, Console/Diagnostics and Validation. Resizable and collapsible.

## Dashboard
New Project, Generate 3D Asset, Import Model, Recent Projects, Recent Generations, storage and compute usage.

## Mobile layout
Android is not a squeezed desktop UI. Use bottom navigation, full-screen viewport, bottom-sheet controls, camera/gallery input, compact inspector and cloud generation.

## Interaction principles
Every action has visible feedback. Generation never blocks scene viewing. Jobs persist when navigating away. Confirm destructive operations. Preserve originals and provide versions/undo. Unsupported controls must be labelled, not shown as inert buttons.
