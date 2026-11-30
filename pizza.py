import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from pr23 import Ui_MainWindow


class MyApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Добавляем простой дизайн (пункт 3)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f4f9;
            }
            QLabel {
                font-size: 14px;
                color: #333333;
            }
            QLabel#label_title {
                font-size: 18px;
                font-weight: bold;
                color: #d9534f;
            }
            QLabel#label_result {
                font-size: 16px;
                font-weight: bold;
                color: #28a745;
            }
            QLineEdit {
                padding: 5px;
                border: 1px solid #cccccc;
                border-radius: 4px;
                font-size: 14px;
            }
            QPushButton {
                background-color: #ff7f50;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #ff6347;
            }
            QPushButton#btn_clear {
                background-color: #6c757d;
            }
        """)

        # Подключаем кнопки к функциям
        self.btn_calc.clicked.connect(self.calculate)
        self.btn_clear.clicked.connect(self.clear_all)

    def calculate(self):
        name = self.edit_name.text()
        address = self.edit_address.text()
        count_text = self.edit_count.text()

        # Проверка 1: заполнены ли имя и адрес
        if name == "" or address == "":
            QMessageBox.warning(self, "Ошибка", "Введите имя и адрес доставки!")
            return

        # Проверка 2: введено ли число в поле количества (обработка ошибок)
        try:
            count = int(count_text)
            if count <= 0:
                QMessageBox.warning(self, "Ошибка", "Количество должно быть больше нуля!")
                return
        except ValueError:
            QMessageBox.critical(self, "Ошибка ввода", "В поле 'Количество' нужно ввести целое число!")
            return

        # Считаем цену одной пиццы
        if self.radio_small.isChecked():
            price = 300
        else:
            price = 500

        # Прибавляем добавки
        if self.check_cheese.isChecked():
            price += 50
        if self.check_mushrooms.isChecked():
            price += 50

        # Умножаем на количество пицц
        total = price * count

        # Если выбрана кола, прибавляем один раз к заказу
        if self.check_cola.isChecked():
            total += 100

        # Выводим результат на экран и показываем диалоговое окно
        self.label_result.setText(f"Итого: {total} руб.")
        QMessageBox.information(self, "Успешно", f"Спасибо, {name}!\nВаш заказ на сумму {total} руб. оформлен.")

    def clear_all(self):
        # Очищаем все поля
        self.edit_name.clear()
        self.edit_address.clear()
        self.edit_count.clear()
        self.radio_small.setChecked(True)
        self.check_cheese.setChecked(False)
        self.check_mushrooms.setChecked(False)
        self.check_cola.setChecked(False)
        self.label_result.setText("Итого: 0 руб.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
