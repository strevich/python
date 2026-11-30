from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(420, 480)
        # Минимальный и максимальный размер окна (пункт 3)
        MainWindow.setMinimumSize(QtCore.QSize(380, 450))
        MainWindow.setMaximumSize(QtCore.QSize(700, 700))

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Адаптивная верстка через Layout (пункт 3)
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName("verticalLayout")

        # 1. Заголовок
        self.label_title = QtWidgets.QLabel(self.centralwidget)
        self.label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.verticalLayout.addWidget(self.label_title)

        # Форма с полями ввода
        self.formLayout = QtWidgets.QFormLayout()

        # 2-3. Поле Имя
        self.label_name = QtWidgets.QLabel(self.centralwidget)
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.LabelRole, self.label_name)
        self.edit_name = QtWidgets.QLineEdit(self.centralwidget)
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.FieldRole, self.edit_name)

        # 4-5. Поле Адрес
        self.label_address = QtWidgets.QLabel(self.centralwidget)
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.LabelRole, self.label_address)
        self.edit_address = QtWidgets.QLineEdit(self.centralwidget)
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.FieldRole, self.edit_address)

        # 6-7. Поле Количество
        self.label_count = QtWidgets.QLabel(self.centralwidget)
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.LabelRole, self.label_count)
        self.edit_count = QtWidgets.QLineEdit(self.centralwidget)
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.FieldRole, self.edit_count)

        self.verticalLayout.addLayout(self.formLayout)

        # 8-10. Радиокнопки размера
        self.label_size = QtWidgets.QLabel(self.centralwidget)
        self.verticalLayout.addWidget(self.label_size)

        self.radio_small = QtWidgets.QRadioButton(self.centralwidget)
        self.radio_small.setChecked(True)
        self.verticalLayout.addWidget(self.radio_small)

        self.radio_big = QtWidgets.QRadioButton(self.centralwidget)
        self.verticalLayout.addWidget(self.radio_big)

        # 11-14. Флажки (чекбоксы)
        self.label_toppings = QtWidgets.QLabel(self.centralwidget)
        self.verticalLayout.addWidget(self.label_toppings)

        self.check_cheese = QtWidgets.QCheckBox(self.centralwidget)
        self.verticalLayout.addWidget(self.check_cheese)

        self.check_mushrooms = QtWidgets.QCheckBox(self.centralwidget)
        self.verticalLayout.addWidget(self.check_mushrooms)

        self.check_cola = QtWidgets.QCheckBox(self.centralwidget)
        self.verticalLayout.addWidget(self.check_cola)

        # 15-16. Кнопки
        self.btn_calc = QtWidgets.QPushButton(self.centralwidget)
        self.verticalLayout.addWidget(self.btn_calc)

        self.btn_clear = QtWidgets.QPushButton(self.centralwidget)
        self.verticalLayout.addWidget(self.btn_clear)

        # 17. Итоговый текст
        self.label_result = QtWidgets.QLabel(self.centralwidget)
        self.label_result.setAlignment(QtCore.Qt.AlignCenter)
        self.verticalLayout.addWidget(self.label_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Заказ пиццы"))
        self.label_title.setText(_translate("MainWindow", "Оформление заказа пиццы"))
        self.label_name.setText(_translate("MainWindow", "Ваше имя:"))
        self.label_address.setText(_translate("MainWindow", "Адрес доставки:"))
        self.label_count.setText(_translate("MainWindow", "Количество пицц:"))
        self.label_size.setText(_translate("MainWindow", "Выберите размер:"))
        self.radio_small.setText(_translate("MainWindow", "Маленькая (300 руб.)"))
        self.radio_big.setText(_translate("MainWindow", "Большая (500 руб.)"))
        self.label_toppings.setText(_translate("MainWindow", "Добавки:"))
        self.check_cheese.setText(_translate("MainWindow", "Двойной сыр (+50 руб.)"))
        self.check_mushrooms.setText(_translate("MainWindow", "Грибы (+50 руб.)"))
        self.check_cola.setText(_translate("MainWindow", "Добавить колу (+100 руб.)"))
        self.btn_calc.setText(_translate("MainWindow", "Посчитать заказ"))
        self.btn_clear.setText(_translate("MainWindow", "Очистить все"))
        self.label_result.setText(_translate("MainWindow", "Итого: 0 руб."))
