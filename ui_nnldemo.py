# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'nnldemo.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QSizePolicy, QStatusBar,
    QWidget)

class Ui_NNLDemo(object):
    def setupUi(self, NNLDemo):
        if not NNLDemo.objectName():
            NNLDemo.setObjectName(u"NNLDemo")
        NNLDemo.resize(429, 177)
        self.actionQuit = QAction(NNLDemo)
        self.actionQuit.setObjectName(u"actionQuit")
        self.centralwidget = QWidget(NNLDemo)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 30, 71, 16))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 60, 61, 16))
        self.le_first_name = QLineEdit(self.centralwidget)
        self.le_first_name.setObjectName(u"le_first_name")
        self.le_first_name.setGeometry(QRect(130, 30, 231, 26))
        self.le_last_name = QLineEdit(self.centralwidget)
        self.le_last_name.setObjectName(u"le_last_name")
        self.le_last_name.setGeometry(QRect(130, 60, 231, 26))
        NNLDemo.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(NNLDemo)
        self.menubar.setObjectName(u"menubar")
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        NNLDemo.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(NNLDemo)
        self.statusbar.setObjectName(u"statusbar")
        NNLDemo.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionQuit)

        self.retranslateUi(NNLDemo)
        self.actionQuit.triggered.connect(NNLDemo.close)

        QMetaObject.connectSlotsByName(NNLDemo)
    # setupUi

    def retranslateUi(self, NNLDemo):
        NNLDemo.setWindowTitle(QCoreApplication.translate("NNLDemo", u"NNL GUI Demo", None))
        self.actionQuit.setText(QCoreApplication.translate("NNLDemo", u"Quit", None))
        self.label.setText(QCoreApplication.translate("NNLDemo", u"First Name", None))
        self.label_2.setText(QCoreApplication.translate("NNLDemo", u"Last Name", None))
        self.menuFile.setTitle(QCoreApplication.translate("NNLDemo", u"File", None))
    # retranslateUi

