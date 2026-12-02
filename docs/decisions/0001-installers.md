# 0001 - Installers: Electron 22 (Windows) and Capacitor 6 (Android)
Context: owner wants a Windows .exe installer (targets include Windows 7/8/8.1) and an Android APK.
Decision: wrap apps/web_studio. Windows: Electron 22.3.27 (last Electron major supporting Win 7/8/8.1) + NSIS via electron-builder, x64 and ia32. Android: Capacitor 6.1.2 debug-signed APK (sideload).
Deviation from CLAUDE.md rule 1: Electron is allowed ONLY as this pinned legacy version. Qt/PySide2 remains the planned native legacy client.
Known gaps: nothing built or run on Windows 7/8/8.1 or any Android device yet; installer is unsigned (SmartScreen warning); Android WebView may block the "download" links (save project / render PNG) - needs a native file-save bridge.
