# Claude Code Instructions — 3DAI

You are the lead engineer implementing 3DAI. Read README.md and docs/ before changes.

## Mission
Build an independent, professional AI 3D creation studio with Meshy-category workflows plus broader production tools. Windows 7/8 compatibility is a first-class requirement.

## Non-negotiable rules
1. Do not assume Tauri 2, WebView2, current Electron, current Chrome, current Python, current PyTorch or current CUDA works on Windows 7/8.
2. Initial legacy desktop path: Qt 5.15 / PySide2 native client. Verify exact OS editions and architecture in real VMs or hardware. Test Windows 8.0 separately from 8.1.
3. Keep the legacy client lightweight. Heavy AI inference runs on remote GPU workers by default. Local inference is optional and capability-gated.
4. Maintain an actual tested OS/GPU/driver/OpenGL matrix. Never claim universal compatibility.
5. Detect OpenGL capabilities and offer reduced-effects/fallback mode.
6. Meshy is a product-category reference only. Do not copy proprietary source, branding, assets or protected UI.
7. AI models live behind provider-neutral adapters. Model weights never load in the API process.
8. Long jobs have persistent queued/running/succeeded/failed/cancelled states and truthful progress.
9. Demo generation must say `DEMO — NOT AI GENERATION`.
10. Never commit credentials, user uploads, model weights or private assets.
11. Validate uploads, generate storage IDs, enforce ownership and do not expose local paths or stack traces.
12. Implement small milestones; run tests/builds and report actual results.

## Required order
M0: repo hygiene, legacy Qt shell, backend health endpoint, tests.
M1: projects, asset import/storage, GLB/GLTF preview, transforms.
M2: job queue, adapter contract, honest demo provider.
M3: one real image-to-3D adapter after license/hardware audit.
M4: text-to-3D, concept-image pipeline, materials.
M5: geometry tools, export profiles, validation.
M6: Windows installers, modern web and Android.
M7: Blender automation, Unreal plugin, animation, AI Copilot.

## Workflow
Inspect repository and git status first. Preserve working code. Do not silently change architecture. Write decision records for major changes. Add tests for routes, adapters, state transitions and file operations. Do not claim a build passed unless you ran it. For each task report changed files, commands, test results, untested platforms and known limitations.

## MVP acceptance
Legacy shell launches on tested Win7 SP1 and Win8/8.1 targets; backend health works; user can create a project, import and preview GLB/GLTF, manipulate transforms, save/reopen project, submit a visibly labelled demo job, and retrieve assets.
