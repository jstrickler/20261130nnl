# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'selectables.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QMainWindow, QMenuBar,
    QRadioButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_Selectables(object):
    def setupUi(self, Selectables):
        if not Selectables.objectName():
            Selectables.setObjectName(u"Selectables")
        Selectables.resize(149, 215)
        self.centralwidget = QWidget(Selectables)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(0, 0, 141, 161))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.radioButton_2 = QRadioButton(self.verticalLayoutWidget)
        self.radioButton_2.setObjectName(u"radioButton_2")
        self.radioButton_2.setChecked(True)

        self.verticalLayout.addWidget(self.radioButton_2)

        self.radioButton_3 = QRadioButton(self.verticalLayoutWidget)
        self.radioButton_3.setObjectName(u"radioButton_3")

        self.verticalLayout.addWidget(self.radioButton_3)

        self.radioButton = QRadioButton(self.verticalLayoutWidget)
        self.radioButton.setObjectName(u"radioButton")

        self.verticalLayout.addWidget(self.radioButton)

        self.checkBox = QCheckBox(self.verticalLayoutWidget)
        self.checkBox.setObjectName(u"checkBox")

        self.verticalLayout.addWidget(self.checkBox)

        Selectables.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Selectables)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 149, 25))
        Selectables.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Selectables)
        self.statusbar.setObjectName(u"statusbar")
        Selectables.setStatusBar(self.statusbar)

        self.retranslateUi(Selectables)

        QMetaObject.connectSlotsByName(Selectables)
    # setupUi

    def retranslateUi(self, Selectables):
        Selectables.setWindowTitle(QCoreApplication.translate("Selectables", u"Selectable Buttons", None))
        self.radioButton_2.setText(QCoreApplication.translate("Selectables", u"Milk", None))
        self.radioButton_3.setText(QCoreApplication.translate("Selectables", u"Half-and-half", None))
        self.radioButton.setText(QCoreApplication.translate("Selectables", u"Soy Milk", None))
#if QT_CONFIG(tooltip)
        self.checkBox.setToolTip(QCoreApplication.translate("Selectables", u"Check to add sugar", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox.setText(QCoreApplication.translate("Selectables", u"Sugar", None))
    # retranslateUi

