import sys
from PySide6.QtWidgets import QMainWindow, QApplication
from ui_statusbar import Ui_StatusBar

class StatusBarMain(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        self._count = 0

        # Setup the user interface from Designer.
        self.ui = Ui_StatusBar()
        self.ui.setupUi(self)

        self.ui.btAddGuest.clicked.connect(self._pushed)
        self.ui.btRemoveGuest.clicked.connect(self._pulled)
        self._update_statusbar(0) # do initial status bar update

    def _pushed(self, ev):
        self._update_statusbar(1)

    def _pulled(self, ev):
        if self._count > 0:
            self._update_statusbar(-1)

    def _update_statusbar(self, value):
        self._count += value
        msg = "Guest count: " + str(self._count)
        self.ui.statusbar.showMessage(msg, 0) # show message, 0 means no timeout, >= 0 means timeout in seconds


if __name__ == '__main__':
    app = QApplication(sys.argv)
    main = StatusBarMain()
    main.show()
    app.exec()


