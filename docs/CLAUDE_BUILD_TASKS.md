# Claude Build Tasks

1. Audit repository and propose task plan without rewriting architecture.
2. Complete legacy PySide2 shell with approved 3DAI layout, navigation, viewport capability detection and fallback. Report actual OS tests.
3. Complete FastAPI project/asset endpoints, safe storage, upload validation and tests.
4. Implement actual GLB/GLTF rendering in legacy client. If legacy rendering library is unsuitable, document a separate preview process or optional modern client; do not fake 3D with a static image.
5. Add persistent job queue and visibly labelled demo provider.
6. Research current 3D models; fill license register and select a model based on actual worker GPU and commercial terms.
7. Implement one real image-to-3D adapter, then text-to-3D, materials and later pro tools.
8. Build modern web and Android clients against same API/project format.

For each task report changed files, commands, tests, actual test results, untested OS versions and known limitations. No untested build may be reported as successful.

## Progress log (2026-12-02)
- Added `core/threedai_core`: pure-Python FBX reader, GLB writer, UV-less vertex-colour texturing, CLI (`python -m threedai_core.cli inspect|texture`).
- Tests: `python tests/test_core.py` (unittest; no network deps).
- NOT done: PySide2 shell changes (PySide2/FastAPI/pytest could not be installed in the build sandbox - no network), backend tests, any Windows 7/8 testing. M0/M1 remain open.
- Texturing is procedural vertex paint. It is NOT AI generation and not UV image texturing.
