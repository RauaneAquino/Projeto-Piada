import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt


class Piada(QMainWindow):
    def __init__(self):
        super().__init__()


        self.setWindowTitle('Piada do dia')
        self.setGeometry(100, 100, 800, 350)

        widget_central = QWidget()
        self.setCentralWidget(widget_central)


        layout = QVBoxLayout()
        self.nome_piada = QLabel('Clique no botão para buscar uma piada!')
        self.nome_piada.setFont(QFont("Arial", 16, QFont.Bold))
        self.nome_piada.setAlignment(Qt.AlignCenter)

        self.resposta_piada = QLabel('')
        self.resposta_piada.setFont(QFont("Arial", 12))
        self.resposta_piada.setStyleSheet('color: red; background-color: aqua')
        self.resposta_piada.setAlignment(Qt.AlignCenter)

        self.buscar_piada = QPushButton('Buscar Piada')
        self.buscar_piada.clicked.connect(self._buscar_piada)

        layout.addWidget(self.nome_piada)
        layout.addWidget(self.resposta_piada)
        layout.addWidget(self.buscar_piada)


        widget_central.setLayout(layout)

    def _buscar_piada(self):
        resposta_piada = requests.get('https://eloquent-sprite-818b50.netlify.app/.netlify/functions/api/random_joke')
        data = resposta_piada.json()
        # print(data['setup'])
        self.nome_piada.setText(data['setup'])
        # print(data['punchline'])
        self.resposta_piada.setText(data['punchline'])


app = QApplication(sys.argv)
window = Piada()
window.show()
sys.exit(app.exec_())