import sys
from PyQt6.QtWidgets import QApplication
from ui.screens.login_screen import LoginScreen
from ui.screens.dashboard_screen import DashboardScreen

def main() -> None:
    app = QApplication(sys.argv)
    window = LoginScreen()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()