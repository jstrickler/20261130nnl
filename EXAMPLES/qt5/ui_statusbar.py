# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'statusbar.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_StatusBar(object):
    def setupUi(self, StatusBar):
        if not StatusBar.objectName():
            StatusBar.setObjectName(u"StatusBar")
        StatusBar.resize(217, 165)
        self.centralwidget = QWidget(StatusBar)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(0, 0, 201, 93))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.btAddGuest = QPushButton(self.verticalLayoutWidget)
        self.btAddGuest.setObjectName(u"btAddGuest")

        self.verticalLayout.addWidget(self.btAddGuest)

        self.btRemoveGuest = QPushButton(self.verticalLayoutWidget)
        self.btRemoveGuest.setObjectName(u"btRemoveGuest")

        self.verticalLayout.addWidget(self.btRemoveGuest)

        StatusBar.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(StatusBar)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 217, 30))
        StatusBar.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(StatusBar)
        self.statusbar.setObjectName(u"statusbar")
        StatusBar.setStatusBar(self.statusbar)

        self.retranslateUi(StatusBar)

        QMetaObject.connectSlotsByName(StatusBar)
    # setupUi

    def retranslateUi(self, StatusBar):
        StatusBar.setWindowTitle(QCoreApplication.translate("StatusBar", u"StatusBar", None))
#if QT_CONFIG(tooltip)
        self.label.setToolTip(QCoreApplication.translate("StatusBar", u"I'm a tooltip!", None))
#endif // QT_CONFIG(tooltip)
        self.label.setText(QCoreApplication.translate("StatusBar", u"Welcome to our hotel!", None))
        self.btAddGuest.setText(QCoreApplication.translate("StatusBar", u"Add guest", None))
        self.btRemoveGuest.setText(QCoreApplication.translate("StatusBar", u"Remove guest", None))
    # retranslateUi

