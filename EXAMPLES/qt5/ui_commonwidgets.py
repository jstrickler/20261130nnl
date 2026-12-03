# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'commonwidgets.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_CommonWidgets(object):
    def setupUi(self, CommonWidgets):
        if not CommonWidgets.objectName():
            CommonWidgets.setObjectName(u"CommonWidgets")
        CommonWidgets.resize(336, 196)
        self.actionQuit = QAction(CommonWidgets)
        self.actionQuit.setObjectName(u"actionQuit")
        self.centralwidget = QWidget(CommonWidgets)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.btPushMe = QPushButton(self.centralwidget)
        self.btPushMe.setObjectName(u"btPushMe")

        self.gridLayout.addWidget(self.btPushMe, 0, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.labName = QLabel(self.centralwidget)
        self.labName.setObjectName(u"labName")

        self.horizontalLayout.addWidget(self.labName)

        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")

        self.horizontalLayout.addWidget(self.lineEdit)


        self.gridLayout.addLayout(self.horizontalLayout, 1, 0, 1, 1)

        self.cbFruits = QComboBox(self.centralwidget)
        self.cbFruits.setObjectName(u"cbFruits")

        self.gridLayout.addWidget(self.cbFruits, 2, 0, 1, 1)

        CommonWidgets.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(CommonWidgets)
        self.menubar.setObjectName(u"menubar")
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        CommonWidgets.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(CommonWidgets)
        self.statusbar.setObjectName(u"statusbar")
        CommonWidgets.setStatusBar(self.statusbar)
#if QT_CONFIG(shortcut)
        self.labName.setBuddy(self.lineEdit)
#endif // QT_CONFIG(shortcut)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionQuit)

        self.retranslateUi(CommonWidgets)
        self.actionQuit.triggered.connect(CommonWidgets.close)

        QMetaObject.connectSlotsByName(CommonWidgets)
    # setupUi

    def retranslateUi(self, CommonWidgets):
        CommonWidgets.setWindowTitle(QCoreApplication.translate("CommonWidgets", u"Common Widgets", None))
        self.actionQuit.setText(QCoreApplication.translate("CommonWidgets", u"Quit", None))
        self.btPushMe.setText(QCoreApplication.translate("CommonWidgets", u"PushButton", None))
        self.labName.setText(QCoreApplication.translate("CommonWidgets", u"&Name", None))
        self.menuFile.setTitle(QCoreApplication.translate("CommonWidgets", u"File", None))
    # retranslateUi

