import sys

from PySide6.QtWidgets import QMainWindow, QApplication
from ui_nnldemo import Ui_NNLDemo

class NNLDemoMain(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        # Set up the user interface from Designer.
        self.ui = Ui_NNLDemo()
        self.ui.setupUi(self)

        # Connect up menu actions
        # self.ui.actionQuit.triggered.connect(self.close)

        # Connect up buttons.
        # self.ui.BUTTON_NAME.clicked.connect(self._pushed)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    main = NNLDemoMain()
    main.show()
    app.exec()


