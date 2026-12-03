# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'validators.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Validators(object):
    def setupUi(self, Validators):
        if not Validators.objectName():
            Validators.setObjectName(u"Validators")
        Validators.resize(386, 253)
        self.actionQuit = QAction(Validators)
        self.actionQuit.setObjectName(u"actionQuit")
        self.centralwidget = QWidget(Validators)
        self.centralwidget.setObjectName(u"centralwidget")
        self.formLayoutWidget = QWidget(self.centralwidget)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(10, 10, 341, 131))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setFieldGrowthPolicy(QFormLayout.FieldsStayAtSizeHint)
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.lab_alphanum = QLabel(self.formLayoutWidget)
        self.lab_alphanum.setObjectName(u"lab_alphanum")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lab_alphanum)

        self.le_alphanum = QLineEdit(self.formLayoutWidget)
        self.le_alphanum.setObjectName(u"le_alphanum")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.le_alphanum)

        self.lab_letters_space = QLabel(self.formLayoutWidget)
        self.lab_letters_space.setObjectName(u"lab_letters_space")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lab_letters_space)

        self.le_lcspace = QLineEdit(self.formLayoutWidget)
        self.le_lcspace.setObjectName(u"le_lcspace")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.le_lcspace)

        self.lab_nums_1_100 = QLabel(self.formLayoutWidget)
        self.lab_nums_1_100.setObjectName(u"lab_nums_1_100")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lab_nums_1_100)

        self.le_nums_1_100 = QLineEdit(self.formLayoutWidget)
        self.le_nums_1_100.setObjectName(u"le_nums_1_100")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.le_nums_1_100)

        self.lab_float = QLabel(self.formLayoutWidget)
        self.lab_float.setObjectName(u"lab_float")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lab_float)

        self.le_float = QLineEdit(self.formLayoutWidget)
        self.le_float.setObjectName(u"le_float")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.le_float)

        self.bt_save = QPushButton(self.centralwidget)
        self.bt_save.setObjectName(u"bt_save")
        self.bt_save.setGeometry(QRect(140, 170, 110, 32))
        Validators.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Validators)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 386, 22))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        Validators.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Validators)
        self.statusbar.setObjectName(u"statusbar")
        Validators.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionQuit)

        self.retranslateUi(Validators)
        self.actionQuit.triggered.connect(Validators.close)

        QMetaObject.connectSlotsByName(Validators)
    # setupUi

    def retranslateUi(self, Validators):
        Validators.setWindowTitle(QCoreApplication.translate("Validators", u"MainWindow", None))
        self.actionQuit.setText(QCoreApplication.translate("Validators", u"Quit", None))
        self.lab_alphanum.setText(QCoreApplication.translate("Validators", u"Alphanumeric", None))
        self.lab_letters_space.setText(QCoreApplication.translate("Validators", u"Lower case letters and spaces", None))
        self.lab_nums_1_100.setText(QCoreApplication.translate("Validators", u"Numbers 1 to 100", None))
        self.lab_float.setText(QCoreApplication.translate("Validators", u"Floating point", None))
        self.bt_save.setText(QCoreApplication.translate("Validators", u"Save", None))
        self.menuFile.setTitle(QCoreApplication.translate("Validators", u"File", None))
    # retranslateUi

