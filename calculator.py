import sys
from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QLabel
from PyQt6.QtCore import Qt

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.initUI()

    def initUI(self):
        self.display = QLabel()
        self.display.setText("0")
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)

        self.current_value = "0"
        self.previous_value = "0"
        self.current_operator = ""
        self.previous_operator = ""
        
        self.clearBtn = QPushButton("C")
        self.clearBtn.clicked.connect(self.on_clear)

        self.decimalBtn = QPushButton(".")
        self.decimalBtn.clicked.connect(self.on_decimal_click)

        self.equalsBtn = QPushButton("=")
        self.equalsBtn.clicked.connect(self.calculate)

        self.operators = ['+', '-', '*', '/']
        self.operatorsBtn = [QPushButton(op) for op in self.operators]
        self.numbersBtn = [QPushButton(str(i)) for i in range(10)]

        for number in self.numbersBtn:
            number.clicked.connect(self.on_button_click)

        for operator in self.operatorsBtn:
            operator.clicked.connect(self.on_operator_click)

        calcLayout = QGridLayout()
        calcLayout.addWidget(self.display, 0, 0, 1, 4)

        # Add clear button
        calcLayout.addWidget(self.clearBtn, 2, 3)
            
        for i, number in enumerate(reversed(self.numbersBtn)):
            row, col = divmod(i, 3)
            calcLayout.addWidget(number, row+3, col)

        for i, operator in enumerate(self.operatorsBtn):
            calcLayout.addWidget(operator, i+3, 3)

        # Add decimal and equals button
        calcLayout.addWidget(self.decimalBtn, 6, 1)
        calcLayout.addWidget(self.equalsBtn, 6, 2)

        self.setLayout(calcLayout)

    def on_button_click(self):
        value = self.sender().text()

        if self.current_value == "0":
            self.current_value = value
        else:
            self.current_value += value
        
        self.display.setText(self.current_value)

    def on_operator_click(self):
        operator = self.sender().text()
        
        if self.current_operator == "":
            self.previous_value = self.current_value
            self.current_value = "0"
            self.current_operator = operator
        else:
            self.calculate()
            self.previous_value = self.current_value
            self.current_value = "0"
            self.current_operator = operator

    
    def calculate(self):
        if self.current_operator == "+":
            result = float(self.previous_value) + float(self.current_value)
        elif self.current_operator == "-":
            result = float(self.previous_value) - float(self.current_value)
        elif self.current_operator == "*":
            result = float(self.previous_value) * float(self.current_value)
        elif self.current_operator == "/":
            if self.current_value != "0":
                result = float(self.previous_value) / float(self.current_value)
            else:
                result = "Error"
        
        self.display.setText(str(result))
        self.current_value = str(result)
        self.current_operator = ""

    # Handle decimal point input
    def on_decimal_click(self):
        if "." not in self.current_value:
            self.current_value += "."
            self.display.setText(self.current_value)

    # Clear inputted values and reset the calculator
    def on_clear(self):
        self.current_value = "0"
        self.previous_value = "0"
        self.current_operator = ""
        self.display.setText("0")

app = QApplication(sys.argv)
calculator = Calculator()
calculator.show()
sys.exit(app.exec())