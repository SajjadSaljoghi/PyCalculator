from PySide6.QtWidgets import QMainWindow,QApplication,QPushButton
from PySide6.QtCore import Qt
from functools import partial
from ui_calculator import Ui_MainWindow
from calculator import Calculator


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.calculator = Calculator()
        self.DIGITS = "0123456789"
        self.key_map = {}
        for i in range(10):
            btn: QPushButton = getattr(self.ui, f"btn_{i}")
            btn.clicked.connect(partial(self.calculate, btn.objectName()))
            self.key_map[getattr(Qt.Key, f"Key_{i}")] = btn         
        self.operators = {
            "Plus": "btn_sum",
            "Minus": "btn_sub",
            "Asterisk": "btn_multiply",
            "Slash": "btn_divide",
            "Equal": "btn_equal",
            "Return" : "btn_equal",
            "Backspace" : "btn_back",
            "C" : "btn_clear"
        }
        for key_name , btn_name in self.operators.items():
            if btn_name == "btn_back":
                self.key_map[getattr(Qt.Key, f"Key_{key_name}")] = "btn_back"
            else:
                btn: QPushButton = getattr(self.ui, btn_name)
                btn.clicked.connect(partial(self.calculate, btn.objectName()))
                self.key_map[getattr(Qt.Key, f"Key_{key_name}")] = btn

    def keyPressEvent(self, event):
        key = event.key()
        if key in self.key_map:
            if self.key_map[key] == "btn_back":
                self.calculate(self.key_map[key])
            else:
                button : QPushButton = self.key_map[key]
                button.animateClick()
    
    def handle_operator(self, op: str):
        for operator in ['+','-','*','/']:
            if operator in self.ui.lbl_result.text():
                parts = self.ui.lbl_result.text().split(" ")
                self.calculate_2_numbers(parts[1])
                break
        self.calculate_2_numbers(op)

    def calculate_2_numbers(self,operation:str):
        if self.calculator.number1 == 0:
            self.calculator.number1 = int(self.ui.result.text())
            self.calculator.operation = operation
            self.ui.lbl_result.setText(f"{self.calculator.number1} {self.calculator.operation} ")
            self.ui.result.setText("")
        elif self.calculator.number1 != 0 and self.calculator.number2 == 0:
            if self.ui.lbl_result.text() != "" and self.ui.result.text() != "":
                self.calculator.number2 = int(self.ui.result.text())
                self.calculator.calculate()
                self.calculator.number1 = self.calculator.result
                self.calculator.number2 = 0
            self.calculator.operation = operation
            self.ui.lbl_result.setText(f"{self.calculator.number1} {self.calculator.operation} ")
            self.ui.result.setText("")

    def calculate(self,name : str):
        if name[-1] in self.DIGITS:
            value = name[-1]
            if self.calculator.operation == "":
                result_text = self.ui.result.text()
                result_text += value
                self.ui.result.setText(result_text)
                self.ui.lbl_result.setText(f"{result_text} ")
            else:
                result_text = self.ui.result.text()
                result_text += value
                self.ui.result.setText(result_text)
                self.ui.lbl_result.setText(f"{self.calculator.number1} {self.calculator.operation} {result_text}")
        elif name.endswith("back"):
            if self.ui.result.text() != "":
                current_text = self.ui.result.text()[:-1]
                self.ui.result.setText(current_text)
                self.ui.lbl_result.setText(f"{self.calculator.number1} {self.calculator.operation} {current_text}")
        elif name.endswith("sum"):
            self.handle_operator("+")
        elif name.endswith("sub"):
            self.handle_operator("-")
        elif name.endswith("multiply"):
            self.handle_operator("*")
        elif name.endswith("divide"):
            self.handle_operator("/")
        elif name.endswith("equal"):
            for operator in ['+','-','*','/']:
                if operator in self.ui.lbl_result.text():
                    parts = self.ui.lbl_result.text().split(" ")
                    self.calculate_2_numbers(parts[1])
                    break
            self.ui.lbl_result.setText("")
            self.ui.result.setText(str(self.calculator.number1))
        elif name.endswith("clear"):
            self.ui.result.setText("")
            self.calculator.number1 = 0
            self.calculator.number2 = 0
            self.calculator.result = 0
            self.calculator.operation = ""
            self.ui.lbl_result.setText("")
            
app = QApplication([])
main = MainWindow()
main.show()
app.exec()