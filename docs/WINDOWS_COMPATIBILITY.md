# Windows 7 / 8 Compatibility Plan

## Separate capability requirements
1. Application launch compatibility.
2. Local 3D rendering performance.
3. Local AI inference capability.
These are not equivalent. A legacy PC can run the client and preview assets while remote GPUs generate them.

## Target matrix — must be verified
| OS target | Strategy | Status |
|---|---|---|
| Windows 7 SP1 x64 | Qt 5.15 / PySide2 client; cloud AI | Must test |
| Windows 7 SP1 x86 | Separate 32-bit assessment; limited support likely | Not promised |
| Windows 8.0 | Separate test; do not assume 8.1 compatibility | Must test |
| Windows 8.1 x64 | Qt 5.15 / PySide2 client; cloud AI | Must test |
| Windows 10/11 | Legacy client first; modern client optional | Must test |
| Android | Companion app; cloud AI | Separate build |
| Modern browsers | Web client | Browser matrix required |

## Legacy stack
- Python 3.8 is the final Python feature series supporting Windows 7, but package availability/security must be assessed.
- PySide2 / Qt 5.15 is the proposed legacy GUI path; verify exact build and OS.
- Avoid WebView2, Tauri 2 and current Electron as dependencies for Win7/8.
- Use Qt Widgets and Qt OpenGL widget with capability checks.
- Pin all dependencies. Do not upgrade without rerunning legacy tests.
- Verify TLS/certificate behavior; never disable certificate verification.
- Build separate installers and test on clean VMs.

## AI strategy
Default to remote GPU inference on supported worker infrastructure. Local inference is optional only when GPU, VRAM, driver, OS, Python, CUDA and model requirements all match.

## Graphics fallback
Detect OpenGL version/vendor/renderer/extensions. Offer full, compatibility/reduced-effects, and static/remote preview modes. Do not assume CPU/RAM alone guarantees viewport performance.

## Test matrix
Record OS edition/service pack/architecture, CPU/RAM, GPU/driver/VRAM, OpenGL, resolution, app/dependency versions and install/launch/login/upload/preview/generation/download/update/uninstall outcomes.

Publish only tested combinations. Windows 7/8 are legacy systems; modern browser and AI stacks may not support them. Do not claim universal compatibility.
