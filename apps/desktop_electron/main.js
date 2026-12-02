// 3DAI desktop shell. Electron 22 is the last major version that supports Windows 7/8/8.1.
const { app, BrowserWindow, Menu } = require("electron");
const path = require("path");
if (process.env.THREEDAI_SAFE === "1") app.disableHardwareAcceleration(); // fallback for bad GPU drivers
function create() {
  const w = new BrowserWindow({
    width: 1400, height: 860, minWidth: 900, minHeight: 600, backgroundColor: "#0b0b0d",
    title: "3DAI Studio", icon: path.join(__dirname, "build", "icon.png"),
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true }
  });
  Menu.setApplicationMenu(null);
  w.loadFile(path.join(__dirname, "app", "index.html"));
}
app.whenReady().then(create);
app.on("window-all-closed", () => app.quit());
