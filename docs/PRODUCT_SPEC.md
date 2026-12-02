# 3DAI Product Specification

## Positioning
A professional AI 3D creation studio. The core workflow: choose a mode, enter a prompt or upload references, configure supported options, submit generation, inspect the result, refine, and export.

## Main modes
- Text to 3D
- Image to 3D
- Multi-view to 3D
- Concept image to 3D
- AI texture/material generation
- Existing model enhancement and processing

## Asset categories
Props, vehicles, characters, creatures, architecture, environments, furniture, product visualization and game assets.

## Main workspaces
Dashboard, Generate, Scene Editor, Materials, Animation, Game Ready, Asset Library, History, Export Center and AI Copilot.

## Generation controls
Only expose settings supported by the selected provider: prompt, negative prompt, reference images, style/quality, geometry/texture mode, polygon target, seed, output format, provider/model/version. Do not fabricate ETA or unsupported controls.

## Result provenance
Show provider, exact model version, parameters, timestamp, preview, available export formats and warnings about topology, UVs, textures or mesh quality. Preserve source assets and create versions rather than overwriting.

## MVP editing
Orbit/pan/zoom, select, move, rotate, scale, visibility, hierarchy, basic material preview, import/export. Sculpting, retopology, UV editing, texture painting, rigging and animation follow later.

## AI Copilot
Can inspect scene/project metadata and propose edits. Destructive actions require explicit approval and should be undoable. Never execute arbitrary shell or code from prompts.

## Exports
Prioritize GLB/glTF, then OBJ, FBX, STL, PLY, USD/USDZ subject to implementation and licensing. Separate general, Blender, Unreal, Unity, 3D-printing and web-preview profiles. Never call a model game-ready until validation passes.
