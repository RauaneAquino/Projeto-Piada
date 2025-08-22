import sys
from PyQt5.QtWidgets import QApplication, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMainWindow, QSizePolicy, \
    QWidget, QSpacerItem, QListWidget
from PyQt5.uic.properties import QtWidgets


class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.nome = QLabel()
        self.nome.setText("Nome")

        self.campo = QLineEdit()

        self.botao = QPushButton("Adicionar na lista")
        self.botao.clicked.connect(self.clique_botao)
        self.lista = QListWidget()
        espaco = QSpacerItem(0, 0, QSizePolicy.Fixed, QSizePolicy.Expanding)

        layout = QVBoxLayout()
        layout.addWidget(self.nome)
        layout.addWidget(self.campo)
        layout.addWidget(self.botao)
        layout.addWidget(self.lista)
        layout.addItem(espaco)


        self.componentes = QWidget()
        self.componentes.setLayout(layout)

        self.setCentralWidget(self.componentes)

        self.setWindowTitle("Aplicação PyQt")
        self.setGeometry(100, 100, 600, 400)

    def clique_botao(self):
        nome = self.campo.text()
        if nome:
            self.lista.addItem(nome)
            self.campo.setText('')





app = QApplication(sys.argv)
window = JanelaPrincipal()
window.show()
sys.exit(app.exec_())