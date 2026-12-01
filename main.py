

from PyQt5 import QtCore, QtGui, QtWidgets
import newp
import newc
from crud import read_all_products , create_factor , update_factor , create_factor_all_details , delete_factor_details
from mycodes import myToday

class Ui_MainWindow(object):
    def __init__(self):
        self.factorItems = []
        self.cid = 1
        self.fid = -1

    def mySignals(self):
        self.pushButtonAdd.clicked.connect(self.addToFactor)
        self.comboBoxProductName.currentIndexChanged.connect(self.enableAddBtn)
        self.spinBoxNo.valueChanged.connect(self.enableAddBtn)
        self.tableWidget.clicked.connect(self.addDelete)
        self.actionExit.triggered.connect(exit)
        self.actionNew_Factor.triggered.connect(self.newFactor)
        self.actionNew_Product.triggered.connect(self.newProduct)
        self.pushButtonSave.clicked.connect(self.saveFactor)
        self.actionNew_Customer.triggered.connect(self.newCustomer)

    def newCustomer(self):
        DialogNewCustomer = QtWidgets.QDialog()
        ui = newc.Ui_DialogNewCustomer()
        ui.setupUi(DialogNewCustomer)
        ui.pushButton.clicked.connect(lambda: self.setCustomer(ui, DialogNewCustomer))
        DialogNewCustomer.exec_()

    def setCustomer(self, ui , dialog):
        if ui.cid != -1:
            self.cid = ui.cid
            self.lineEditCId.setText(str(self.cid))
            self.lineEditCName.setText(ui.lineEditName.text())
            dialog.close() 

    def saveFactor(self):
        if self.cid == -1:
            self.newCustomer()
        if self.cid != -1:
            myTotal = float(self.lineEditTotal.text())

            if self.fid == -1:
                self.fid = create_factor(cid= self.cid , date= myToday()  , total=myTotal)
            else:
                update_factor(fid = self.fid , total= myTotal)

            delete_factor_details(fid = self.fid)
            myDetails = [(self.fid, item['Id'] , item['No'] , item['Price'] , item['Total'])  for item in self.factorItems]
            create_factor_all_details(myList=myDetails)
            self.pushButtonSave.setEnabled(False)


    def newProduct(self):
        newProduct = QtWidgets.QDialog()
        ui = newp.Ui_newProduct()
        ui.setupUi(newProduct)
        newProduct.exec_()
        self.showComboBox()

    def newFactor(self):
        if not self.pushButtonSave.isEnabled():
            self.fid = -1
            self.cid = -1
            self.factorItems.clear()
            self.comboBoxProductName.setCurrentIndex(0)
            self.spinBoxNo.setValue(0)        
            self.showTable()

    def addDelete(self):
        row = self.tableWidget.currentRow()
        col = self.tableWidget.currentColumn()
        if col == 5 : # ADD
            self.factorItems[row]['No'] += 1
            self.factorItems[row]['Total'] = self.factorItems[row]['Price'] * self.factorItems[row]['No']
        elif col == 6: #Delete
            self.factorItems[row]['No'] -= 1
            self.factorItems[row]['Total'] = self.factorItems[row]['Price'] * self.factorItems[row]['No']
            if self.factorItems[row]['No'] == 0:
                self.factorItems.pop(row)
        self.showTable()    
        self.pushButtonSave.setEnabled(True)

    def enableAddBtn(self):
        self.pushButtonAdd.setEnabled(self.comboBoxProductName.currentIndex() and self.spinBoxNo.value())

    def addToFactor(self):    
        index = self.comboBoxProductName.currentIndex()
        newItem = {
                    'Id': self.productList[index]['Id'] , 
                    'Name':self.productList[index]['Name'] , 
                    'Price':self.productList[index]['Price'], 
                    'No': self.spinBoxNo.value() , 
                    'Total':self.productList[index]['Price'] * self.spinBoxNo.value()
                }
        for item in self.factorItems:
            if item['Id'] == newItem['Id']:
                item['No'] += newItem['No']
                item['Total'] = item['Price'] * item['No']
                break
        else:
            self.factorItems.append(newItem)
        self.showTable()
        self.comboBoxProductName.setCurrentIndex(0)
        self.spinBoxNo.setValue(0)
        self.pushButtonSave.setEnabled(True)

    def showComboBox(self):
        data = read_all_products()
        self.productList= [{'Id':item[0] , 'Name':item[1], 'Price':item[2]} for item in data]
        self.productList.insert(0 , {'Id':-1 , 'Name':'' , 'Price':0})     
        self.comboBoxProductName.clear()
        for item in self.productList:
            self.comboBoxProductName.addItem(item['Name'])

    def showTable(self):
        total = sum([item['Total'] for item in self.factorItems])
        self.lineEditTotal.setText(str(total))
        colNames = ['Id' , 'Name' , 'No' , 'Price' , 'Total' , 'Add' , 'Delete']
        rowCount = len(self.factorItems)
        colCount = len(colNames)
        self.tableWidget.setColumnCount(colCount)
        self.tableWidget.setRowCount(rowCount)
        # تعریف فونت بولد
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        # تعریف شماره سطرها
        for row in range(rowCount):
            item = QtWidgets.QTableWidgetItem()
            item.setFont(font)
            item.setText(str(row+1))
            self.tableWidget.setVerticalHeaderItem(row, item)

        # تعریف عنوان ستون ها
        for col , colName in enumerate(colNames):
            item = QtWidgets.QTableWidgetItem()
            item.setFont(font)
            item.setText(colName)
            self.tableWidget.setHorizontalHeaderItem(col, item)
        # پر کردن جدول با محتوای فاکتور آیتم
        for row in range(rowCount):
            for col in range(colCount-2):
                item = QtWidgets.QTableWidgetItem()
                item.setTextAlignment(QtCore.Qt.AlignCenter)
                item.setFont(font)
                item.setText(str(self.factorItems[row][colNames[col]]))
                item.setFlags(QtCore.Qt.NoItemFlags)
                self.tableWidget.setItem(row, col, item)
        # دکمه اضافه کردن
        for row in range(rowCount):
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            icon = QtGui.QIcon()
            icon.addPixmap(QtGui.QPixmap("pic/add.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)      
            item.setIcon(icon)
            item.setFlags(QtCore.Qt.ItemIsEnabled)
            item.setText('Add')
            self.tableWidget.setItem(row, 5, item)
        # دکمه حذف کردن
        for row in range(rowCount):
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            icon = QtGui.QIcon()
            icon.addPixmap(QtGui.QPixmap("pic/del.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)      
            item.setIcon(icon)
            item.setFlags(QtCore.Qt.ItemIsEnabled)
            item.setText('Del')
            self.tableWidget.setItem(row, 6, item)
          

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.groupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox.setGeometry(QtCore.QRect(10, 0, 700, 61))
        self.groupBox.setObjectName("groupBox")
        self.label = QtWidgets.QLabel(self.groupBox)
        self.label.setGeometry(QtCore.QRect(20, 20, 47, 13))
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.groupBox)
        self.label_2.setGeometry(QtCore.QRect(370, 20, 47, 13))
        self.label_2.setObjectName("label_2")
        self.lineEditCName = QtWidgets.QLineEdit(self.groupBox)
        self.lineEditCName.setEnabled(False)
        self.lineEditCName.setGeometry(QtCore.QRect(60, 20, 241, 20))
        self.lineEditCName.setObjectName("lineEditCName")
        self.lineEditCId = QtWidgets.QLineEdit(self.groupBox)
        self.lineEditCId.setEnabled(False)
        self.lineEditCId.setGeometry(QtCore.QRect(390, 20, 221, 20))
        self.lineEditCId.setObjectName("lineEditCId")
        self.groupBox_2 = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_2.setGeometry(QtCore.QRect(10, 60, 771, 61))
        self.groupBox_2.setObjectName("groupBox_2")
        self.layoutWidget = QtWidgets.QWidget(self.groupBox_2)
        self.layoutWidget.setGeometry(QtCore.QRect(10, 20, 751, 26))
        self.layoutWidget.setObjectName("layoutWidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.layoutWidget)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.label_3 = QtWidgets.QLabel(self.layoutWidget)
        self.label_3.setObjectName("label_3")
        self.horizontalLayout.addWidget(self.label_3)

        self.comboBoxProductName = QtWidgets.QComboBox(self.layoutWidget)
        self.comboBoxProductName.setMinimumSize(QtCore.QSize(400, 0))
        self.comboBoxProductName.setObjectName("comboBoxProductName")


        self.horizontalLayout.addWidget(self.comboBoxProductName)
        self.label_4 = QtWidgets.QLabel(self.layoutWidget)
        self.label_4.setObjectName("label_4")
        self.horizontalLayout.addWidget(self.label_4)
        self.spinBoxNo = QtWidgets.QSpinBox(self.layoutWidget)
        self.spinBoxNo.setObjectName("spinBoxNo")
        self.horizontalLayout.addWidget(self.spinBoxNo)
        spacerItem = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem)
        self.pushButtonAdd = QtWidgets.QPushButton(self.layoutWidget)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("pic/add.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButtonAdd.setIcon(icon)
        self.pushButtonAdd.setObjectName("pushButtonAdd")
        self.horizontalLayout.addWidget(self.pushButtonAdd)

        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(10, 130, 771, 371))
        self.tableWidget.setObjectName("tableWidget")

        self.pushButtonSave = QtWidgets.QPushButton(self.centralwidget)
        self.pushButtonSave.setGeometry(QtCore.QRect(60, 510, 311, 31))
        self.pushButtonSave.setEnabled(False)
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("pic/Save.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButtonSave.setIcon(icon2)
        self.pushButtonSave.setIconSize(QtCore.QSize(25, 25))
        self.pushButtonSave.setObjectName("pushButtonSave")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        self.menuFile = QtWidgets.QMenu(self.menubar)
        self.menuFile.setObjectName("menuFile")
        self.menuCustomer = QtWidgets.QMenu(self.menubar)
        self.menuCustomer.setObjectName("menuCustomer")
        self.menucustomer = QtWidgets.QMenu(self.menuCustomer)
        self.menucustomer.setObjectName("menucustomer")
        self.menuProduct = QtWidgets.QMenu(self.menuCustomer)
        self.menuProduct.setObjectName("menuProduct")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.actionNew_Factor = QtWidgets.QAction(MainWindow)
        self.actionNew_Factor.setObjectName("actionNew_Factor")
        self.actionOpen_Factor = QtWidgets.QAction(MainWindow)
        self.actionOpen_Factor.setObjectName("actionOpen_Factor")
        self.actionExit = QtWidgets.QAction(MainWindow)
        self.actionExit.setObjectName("actionExit")
        self.actionSave_Factor = QtWidgets.QAction(MainWindow)
        self.actionSave_Factor.setIcon(icon2)
        self.actionSave_Factor.setObjectName("actionSave_Factor")
        self.actionNew_Customer = QtWidgets.QAction(MainWindow)
        self.actionNew_Customer.setObjectName("actionNew_Customer")
        self.actionFind_Customer = QtWidgets.QAction(MainWindow)
        self.actionFind_Customer.setObjectName("actionFind_Customer")
        self.actionNew_Product = QtWidgets.QAction(MainWindow)
        self.actionNew_Product.setObjectName("actionNew_Product")
        self.actionEdit_Product = QtWidgets.QAction(MainWindow)
        self.actionEdit_Product.setObjectName("actionEdit_Product")
        self.menuFile.addAction(self.actionNew_Factor)
        self.menuFile.addAction(self.actionOpen_Factor)
        self.menuFile.addAction(self.actionSave_Factor)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)
        self.menucustomer.addAction(self.actionNew_Customer)
        self.menucustomer.addAction(self.actionFind_Customer)
        self.menuProduct.addAction(self.actionNew_Product)
        self.menuProduct.addAction(self.actionEdit_Product)
        self.menuCustomer.addAction(self.menucustomer.menuAction())
        self.menuCustomer.addAction(self.menuProduct.menuAction())
        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuCustomer.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        # بخش هایی که نبود را دستی نوشتم
        self.lineEditTotal = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEditTotal.setReadOnly(True)
        self.lineEditTotal.setGeometry(QtCore.QRect(650, 510, 100, 31))
        self.lineEditTotal.setObjectName("lineEditTotal")

        self.labelTotal = QtWidgets.QLabel(self.centralwidget)
        self.labelTotal.setGeometry(QtCore.QRect(600, 510, 100, 31))
        self.labelTotal.setText('Total')
        self.labelTotal.setObjectName("labelTotal")

        self.showComboBox()
        self.showTable()
        self.mySignals()
        self.pushButtonAdd.setEnabled(False)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.groupBox.setTitle(_translate("MainWindow", "Customer"))
        self.label.setText(_translate("MainWindow", "name :"))
        self.label_2.setText(_translate("MainWindow", "id :"))
        self.groupBox_2.setTitle(_translate("MainWindow", "Product"))
        self.label_3.setText(_translate("MainWindow", "name:"))
        self.label_4.setText(_translate("MainWindow", "No:"))
        self.pushButtonAdd.setText(_translate("MainWindow", "Add"))
        self.pushButtonSave.setText(_translate("MainWindow", "Save"))
        self.menuFile.setTitle(_translate("MainWindow", "File"))
        self.menuCustomer.setTitle(_translate("MainWindow", "other"))
        self.menucustomer.setTitle(_translate("MainWindow", "Customer"))
        self.menuProduct.setTitle(_translate("MainWindow", "Product"))
        self.actionNew_Factor.setText(_translate("MainWindow", "New Factor"))
        self.actionOpen_Factor.setText(_translate("MainWindow", "Open Factor..."))
        self.actionExit.setText(_translate("MainWindow", "Exit"))
        self.actionSave_Factor.setText(_translate("MainWindow", "Save Factor"))
        self.actionNew_Customer.setText(_translate("MainWindow", "New Customer"))
        self.actionFind_Customer.setText(_translate("MainWindow", "Find Customer"))
        self.actionNew_Product.setText(_translate("MainWindow", "New Product"))
        self.actionEdit_Product.setText(_translate("MainWindow", "Edit Product"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
