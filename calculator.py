import sys
from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QHBoxLayout, QPushButton, QLabel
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
        self.current_operator = ""
        self.previous_operator = ""
        
        self.clearBtn = QPushButton("C")
        #self.clearBtn.clicked.connect(self.on_clear) To do

        self.decimalBtn = QPushButton(".")
        #self.decimalBtn.clicked.connect(self.on_button_click) To do

        self.equalsBtn = QPushButton("=")
        #self.equalsBtn.clicked.connect(self.on_button_click) To do

        self.operators = ['+', '-', '*', '/']
        self.operatorsBtn = [QPushButton(op) for op in self.operators]
        self.numbersBtn = [QPushButton(str(i)) for i in range(10)]

        for number in self.numbersBtn:
            number.clicked.connect(self.on_button_click)

        for operator in self.operatorsBtn:
            operator.clicked.connect(self.on_button_click)

        calcLayout = QGridLayout()
        calcLayout.addWidget(self.display, 0, 0, 1, 4)
            

        for i, number in enumerate(reversed(self.numbersBtn)):
            row, col = divmod(i, 3)
            calcLayout.addWidget(number, row+1, col)

        for i, operator in enumerate(self.operatorsBtn):
            calcLayout.addWidget(operator, i+1, 3)

        self.setLayout(calcLayout)

    def on_button_click(self):
        value = self.sender().text()

        if self.current_value == "0" and value.isdigit():
            self.current_value = value
        else:
            self.current_value += value
        
        self.display.setText(self.current_value)

app = QApplication(sys.argv)
calculator = Calculator()
calculator.show()
sys.exit(app.exec())