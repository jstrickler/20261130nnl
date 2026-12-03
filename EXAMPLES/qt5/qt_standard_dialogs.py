# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'standard_dialogs.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_StandardDialogs(object):
    def setupUi(self, StandardDialogs):
        if not StandardDialogs.objectName():
            StandardDialogs.setObjectName(u"StandardDialogs")
        StandardDialogs.resize(285, 221)
        self.actionQuit = QAction(StandardDialogs)
        self.actionQuit.setObjectName(u"actionQuit")
        self.centralwidget = QWidget(StandardDialogs)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(-1, 3, 279, 165))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.btColor = QPushButton(self.verticalLayoutWidget)
        self.btColor.setObjectName(u"btColor")

        self.verticalLayout.addWidget(self.btColor)

        self.btFile = QPushButton(self.verticalLayoutWidget)
        self.btFile.setObjectName(u"btFile")

        self.verticalLayout.addWidget(self.btFile)

        self.btMessage = QPushButton(self.verticalLayoutWidget)
        self.btMessage.setObjectName(u"btMessage")

        self.verticalLayout.addWidget(self.btMessage)

        self.btInput = QPushButton(self.verticalLayoutWidget)
        self.btInput.setObjectName(u"btInput")

        self.verticalLayout.addWidget(self.btInput)

        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        StandardDialogs.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(StandardDialogs)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 285, 25))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        StandardDialogs.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(StandardDialogs)
        self.statusbar.setObjectName(u"statusbar")
        StandardDialogs.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionQuit)

        self.retranslateUi(StandardDialogs)

        QMetaObject.connectSlotsByName(StandardDialogs)
    # setupUi

    def retranslateUi(self, StandardDialogs):
        StandardDialogs.setWindowTitle(QCoreApplication.translate("StandardDialogs", u"StandardDialogs", None))
        self.actionQuit.setText(QCoreApplication.translate("StandardDialogs", u"Quit", None))
        self.btColor.setText(QCoreApplication.translate("StandardDialogs", u"Select Color", None))
        self.btFile.setText(QCoreApplication.translate("StandardDialogs", u"Select File", None))
        self.btMessage.setText(QCoreApplication.translate("StandardDialogs", u"Show Error Message", None))
        self.btInput.setText(QCoreApplication.translate("StandardDialogs", u"Input Text", None))
        self.label.setText(QCoreApplication.translate("StandardDialogs", u"Push a button...", None))
        self.menuFile.setTitle(QCoreApplication.translate("StandardDialogs", u"File", None))
    # retranslateUi

