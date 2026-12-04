# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'wordfinder.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QMenu, QMenuBar, QPlainTextEdit,
    QPushButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_WordFinder(object):
    def setupUi(self, WordFinder):
        if not WordFinder.objectName():
            WordFinder.setObjectName(u"WordFinder")
        WordFinder.resize(408, 353)
        self.actionLoad = QAction(WordFinder)
        self.actionLoad.setObjectName(u"actionLoad")
        self.actionQuit = QAction(WordFinder)
        self.actionQuit.setObjectName(u"actionQuit")
        self.centralwidget = QWidget(WordFinder)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(14, 11, 381, 284))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.labPattern = QLabel(self.verticalLayoutWidget)
        self.labPattern.setObjectName(u"labPattern")

        self.horizontalLayout.addWidget(self.labPattern)

        self.lePattern = QLineEdit(self.verticalLayoutWidget)
        self.lePattern.setObjectName(u"lePattern")

        self.horizontalLayout.addWidget(self.lePattern)

        self.btSearch = QPushButton(self.verticalLayoutWidget)
        self.btSearch.setObjectName(u"btSearch")

        self.horizontalLayout.addWidget(self.btSearch)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.teText = QPlainTextEdit(self.verticalLayoutWidget)
        self.teText.setObjectName(u"teText")

        self.verticalLayout.addWidget(self.teText)

        WordFinder.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(WordFinder)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 408, 25))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        WordFinder.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(WordFinder)
        self.statusbar.setObjectName(u"statusbar")
        WordFinder.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionLoad)
        self.menuFile.addAction(self.actionQuit)

        self.retranslateUi(WordFinder)

        QMetaObject.connectSlotsByName(WordFinder)
    # setupUi

    def retranslateUi(self, WordFinder):
        WordFinder.setWindowTitle(QCoreApplication.translate("WordFinder", u"WordFinder", None))
        self.actionLoad.setText(QCoreApplication.translate("WordFinder", u"Load...", None))
        self.actionQuit.setText(QCoreApplication.translate("WordFinder", u"Quit", None))
        self.labPattern.setText(QCoreApplication.translate("WordFinder", u"Pattern:", None))
        self.btSearch.setText(QCoreApplication.translate("WordFinder", u"Search", None))
        self.menuFile.setTitle(QCoreApplication.translate("WordFinder", u"File", None))
    # retranslateUi

