
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QDoubleValidator
from PyQt5.QtCore import QLocale
from crud import create_product , read_product_by_name , update_product
from mycodes import myToday

class Ui_newProduct(object):
    def mySignals(self):
        self.pushButton.clicked.connect(self.addToDB)

    def addToDB(self):
        myName = self.lineEditName.text().title()
        myPrice = float(self.lineEditPrice.text())
        pid = read_product_by_name(myName)
        if not pid :
            create_product(name=myName , price=myPrice)
            self.labelMsg.setText(f'{myName} Added')
        else:
            update_product(id = pid , price=myPrice)
            self.labelMsg.setText(f'{myName} Updated')

    def setupUi(self, newProduct):
        newProduct.setObjectName("newProduct")
        newProduct.resize(209, 200)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(newProduct.sizePolicy().hasHeightForWidth())
        newProduct.setSizePolicy(sizePolicy)
        self.pushButton = QtWidgets.QPushButton(newProduct)
        self.pushButton.setGeometry(QtCore.QRect(20, 130, 171, 23))
        self.pushButton.setObjectName("pushButton")
        self.labelMsg = QtWidgets.QLabel(newProduct)
        self.labelMsg.setGeometry(QtCore.QRect(20, 160, 171, 16))
        self.labelMsg.setText("")
        self.labelMsg.setAlignment(QtCore.Qt.AlignCenter)
        self.labelMsg.setObjectName("labelMsg")        
        self.widget = QtWidgets.QWidget(newProduct)
        self.widget.setGeometry(QtCore.QRect(20, 20, 171, 101))
        self.widget.setObjectName("widget")
        self.gridLayout = QtWidgets.QGridLayout(self.widget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setObjectName("label")
        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)
        self.lineEditName = QtWidgets.QLineEdit(self.widget)
        self.lineEditName.setObjectName("lineEditName")
        self.gridLayout.addWidget(self.lineEditName, 0, 1, 1, 1)
        self.label_2 = QtWidgets.QLabel(self.widget)
        self.label_2.setObjectName("label_2")
        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)
        self.lineEditPrice = QtWidgets.QLineEdit(self.widget)
        self.lineEditPrice.setObjectName("lineEditPrice")
        validator = QDoubleValidator(0.0, 999999999.99, 2)
        validator.setNotation(QDoubleValidator.StandardNotation)
        validator.setLocale(QLocale(QLocale.English))

        self.lineEditPrice.setValidator(validator)
        self.gridLayout.addWidget(self.lineEditPrice, 1, 1, 1, 1)

        self.retranslateUi(newProduct)
        QtCore.QMetaObject.connectSlotsByName(newProduct)
        self.mySignals()

    def retranslateUi(self, newProduct):
        _translate = QtCore.QCoreApplication.translate
        newProduct.setWindowTitle(_translate("newProduct", "New "+myToday()))
        self.pushButton.setText(_translate("newProduct", "Add To Data Base"))
        self.label.setText(_translate("newProduct", "Name:"))
        self.label_2.setText(_translate("newProduct", "Price"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    newProduct = QtWidgets.QDialog()
    ui = Ui_newProduct()
    ui.setupUi(newProduct)
    newProduct.show()
    sys.exit(app.exec_())
