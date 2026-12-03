# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'events.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenu, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_Events(object):
    def setupUi(self, Events):
        if not Events.objectName():
            Events.setObjectName(u"Events")
        Events.resize(371, 247)
        Events.setMouseTracking(False)
        self.actionQuit = QAction(Events)
        self.actionQuit.setObjectName(u"actionQuit")
        self.actionClear_name_field = QAction(Events)
        self.actionClear_name_field.setObjectName(u"actionClear_name_field")
        self.actionAbout_Event_Demo = QAction(Events)
        self.actionAbout_Event_Demo.setObjectName(u"actionAbout_Event_Demo")
        self.centralwidget = QWidget(Events)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(0, 3, 362, 200))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.labName = QLabel(self.verticalLayoutWidget)
        self.labName.setObjectName(u"labName")

        self.horizontalLayout.addWidget(self.labName)

        self.leName = QLineEdit(self.verticalLayoutWidget)
        self.leName.setObjectName(u"leName")

        self.horizontalLayout.addWidget(self.leName)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pb_A = QPushButton(self.verticalLayoutWidget)
        self.pb_A.setObjectName(u"pb_A")

        self.horizontalLayout_2.addWidget(self.pb_A)

        self.pb_B = QPushButton(self.verticalLayoutWidget)
        self.pb_B.setObjectName(u"pb_B")

        self.horizontalLayout_2.addWidget(self.pb_B)

        self.pb_C = QPushButton(self.verticalLayoutWidget)
        self.pb_C.setObjectName(u"pb_C")

        self.horizontalLayout_2.addWidget(self.pb_C)

        self.pb_D = QPushButton(self.verticalLayoutWidget)
        self.pb_D.setObjectName(u"pb_D")

        self.horizontalLayout_2.addWidget(self.pb_D)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.checkBox = QCheckBox(self.verticalLayoutWidget)
        self.checkBox.setObjectName(u"checkBox")

        self.verticalLayout.addWidget(self.checkBox)

        self.label = QLabel(self.verticalLayoutWidget)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(100, 100))
        self.label.setMouseTracking(True)

        self.verticalLayout.addWidget(self.label)

        Events.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Events)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 371, 22))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuEdit = QMenu(self.menubar)
        self.menuEdit.setObjectName(u"menuEdit")
        self.menuHelp = QMenu(self.menubar)
        self.menuHelp.setObjectName(u"menuHelp")
        Events.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Events)
        self.statusbar.setObjectName(u"statusbar")
        Events.setStatusBar(self.statusbar)
#if QT_CONFIG(shortcut)
        self.labName.setBuddy(self.leName)
#endif // QT_CONFIG(shortcut)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEdit.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        self.menuFile.addAction(self.actionQuit)
        self.menuEdit.addAction(self.actionClear_name_field)
        self.menuHelp.addAction(self.actionAbout_Event_Demo)

        self.retranslateUi(Events)

        QMetaObject.connectSlotsByName(Events)
    # setupUi

    def retranslateUi(self, Events):
        Events.setWindowTitle(QCoreApplication.translate("Events", u"Events", None))
        self.actionQuit.setText(QCoreApplication.translate("Events", u"Quit", None))
        self.actionClear_name_field.setText(QCoreApplication.translate("Events", u"Clear name field", None))
        self.actionAbout_Event_Demo.setText(QCoreApplication.translate("Events", u"About Event Demo", None))
        self.labName.setText(QCoreApplication.translate("Events", u"Enter &Name: ", None))
        self.pb_A.setText(QCoreApplication.translate("Events", u"A", None))
        self.pb_B.setText(QCoreApplication.translate("Events", u"B", None))
        self.pb_C.setText(QCoreApplication.translate("Events", u"C", None))
        self.pb_D.setText(QCoreApplication.translate("Events", u"D", None))
        self.checkBox.setText(QCoreApplication.translate("Events", u"Do you love Python?", None))
        self.label.setText(QCoreApplication.translate("Events", u"Move the mouse over this label", None))
        self.menuFile.setTitle(QCoreApplication.translate("Events", u"File", None))
        self.menuEdit.setTitle(QCoreApplication.translate("Events", u"Edit", None))
        self.menuHelp.setTitle(QCoreApplication.translate("Events", u"Help", None))
    # retranslateUi

