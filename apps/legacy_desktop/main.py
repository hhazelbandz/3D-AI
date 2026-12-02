import sys
from PySide2.QtCore import Qt
from PySide2.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QListWidget, QFrame, QStatusBar

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("3DAI — AI 3D Creation Studio")
        self.resize(1280, 800)
        self.setMinimumSize(900, 600)
        root = QWidget()
        outer = QVBoxLayout(root)
        outer.setContentsMargins(0, 0, 0, 0)
        top = QFrame()
        top.setObjectName("TopBar")
        bar = QHBoxLayout(top)
        brand = QLabel("3DAI")
        brand.setObjectName("Brand")
        bar.addWidget(brand)
        bar.addWidget(QLabel("Untitled Project"))
        bar.addStretch(1)
        for text in ("Undo", "Redo", "Save", "Export"):
            bar.addWidget(QPushButton(text))
        outer.addWidget(top)
        body = QHBoxLayout()
        nav = QListWidget()
        nav.setObjectName("Navigation")
        nav.addItems(["Home", "Generate", "Scene", "Materials", "Animate", "Game Ready", "Assets", "History"])
        nav.setFixedWidth(150)
        body.addWidget(nav)
        left = QFrame()
        left.setObjectName("Panel")
        left.setMinimumWidth(220)
        left_layout = QVBoxLayout(left)
        left_layout.addWidget(QLabel("WORKSPACE"))
        left_layout.addWidget(QLabel("Choose a workspace from navigation."))
        left_layout.addStretch(1)
        body.addWidget(left)
        viewport = QFrame()
        viewport.setObjectName("Viewport")
        view = QVBoxLayout(viewport)
        view.addStretch(1)
        title = QLabel("3D VIEWPORT")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("ViewportTitle")
        hint = QLabel("Interactive renderer is the next implementation milestone.")
        hint.setAlignment(Qt.AlignCenter)
        view.addWidget(title)
        view.addWidget(hint)
        view.addStretch(1)
        body.addWidget(viewport, 1)
        inspector = QFrame()
        inspector.setObjectName("Panel")
        inspector.setFixedWidth(220)
        inspect = QVBoxLayout(inspector)
        inspect.addWidget(QLabel("INSPECTOR"))
        inspect.addWidget(QLabel("Transform"))
        inspect.addWidget(QLabel("Position   X 0   Y 0   Z 0"))
        inspect.addWidget(QLabel("Rotation   X 0   Y 0   Z 0"))
        inspect.addWidget(QLabel("Scale      X 1   Y 1   Z 1"))
        inspect.addStretch(1)
        body.addWidget(inspector)
        body_widget = QWidget()
        body_widget.setLayout(body)
        outer.addWidget(body_widget, 1)
        self.setCentralWidget(root)
        status = QStatusBar()
        status.showMessage("Ready | Legacy shell | AI generation connects to remote backend")
        self.setStatusBar(status)
        self.setStyleSheet("""
        QMainWindow,QWidget{background:#17191f;color:#e8eaf0;font-family:Segoe UI,Arial;font-size:10pt}
        #TopBar{background:#20232b;border-bottom:1px solid #343844}
        #Brand{color:#9aa8ff;font-size:18pt;font-weight:bold}
        #Panel,#Navigation{background:#20232b;border:1px solid #343844}
        #Viewport{background:#111319;border:1px solid #343844}
        #ViewportTitle{color:#aeb8ff;font-size:15pt;font-weight:bold}
        QPushButton{background:#303543;border:1px solid #444b5c;border-radius:4px;padding:6px 12px}
        QPushButton:hover{background:#414a60}
        QListWidget::item{padding:10px 6px}
        QListWidget::item:selected{background:#38436c}
        QStatusBar{background:#20232b;border-top:1px solid #343844}
        """)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec_()

if __name__ == "__main__":
    sys.exit(main())
