# 3DAI — AI 3D Creation Studio

Independent cross-platform AI 3D creation platform. Meshy AI is a workflow-category reference only; do not copy its proprietary code, branding, assets, or protected interface.

## Product
Text-to-3D, image-to-3D, multi-view reconstruction, concept-image generation, AI texturing, PBR materials, 3D preview/editing, mesh diagnostics, animation, game-asset preparation, Blender/Unreal integration and an AI Copilot.

## Critical Windows 7/8 strategy
The owner's computers run Windows 7 and Windows 8. Do not assume modern desktop runtimes, WebView2, Tauri 2, current Electron, current browsers, PyTorch or CUDA support these systems.

- Legacy Windows client: Qt 5.15 / PySide2 native desktop shell, built and tested against exact Windows editions.
- Windows 7 target: Windows 7 SP1 x64 initially; x86 is a separate feasibility test.
- Windows 8.0 and 8.1 must be tested separately; do not assume they are interchangeable.
- Modern Windows 10/11 can receive a separate modern client later.
- Web and Android are separate companion clients.
- Heavy AI generation runs remotely on supported GPU workers by default. Local inference is optional and compatibility-gated.
- The 3D viewport checks OpenGL capability and provides reduced-effects/fallback modes.
- Do not promise universal compatibility without a tested OS/GPU/driver matrix.

UI compatibility, 3D rendering performance and local AI inference are three different capabilities. An older PC may run the client and preview assets while generation happens in the cloud.

## First run: legacy desktop
Requires a compatible Python 3.8 + PySide2/Qt 5.15 environment for the selected Windows target. Pin dependencies and test on clean VMs.
```powershell
cd apps\legacy_desktop
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-legacy.txt
python main.py
```

## Backend
```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Web starter
```powershell
cd apps\web
npm install
npm run dev
```

This repository is an executable starter and implementation specification, not a finished Meshy-equivalent product. Demo generation is explicitly labelled as demo, not AI. Read `CLAUDE.md` first.

## Core toolkit (works today, no GUI needed)
```
cd core
python -m threedai_core.cli inspect  ../samples/model.fbx
python -m threedai_core.cli texture  ../samples/model.fbx out.glb [--reference ref.jpg --ref-blend 0.3] [--up-axis 0|1|2]
python ../tests/test_core.py
```
Texturing is procedural per-vertex paint (no UVs required). It is NOT AI generation.
