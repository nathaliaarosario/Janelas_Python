import sys
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QComboBox, QVBoxLayout, QHBoxLayout, QPushButton,  QTableWidgetItem, QTableWidget

class Caixa2(QWidget):
    def __init__(self):
        super().__init__()


        self.setGeometry(50,50,1200,800)

        # Criar os elementos que irão para a coluna da esquerda
        # criar uma label para adicionar uma imagem e depois adicionar 
        # a coluna da esquerda
        self.imagem_label = QLabel()
        self.imagem_label.setPixmap(QPixmap(".venv/logo.jpg"))
        self.imagem_label.setScaledContents(True)
        self.imagem_label.setFixedSize(570,300)

        self.codigo_produto_label = QLabel("Código do Produto:")


        # Adicionar os elementos que ficarão ao lado esquerdo 
        #a um layout vertical que será da coluna esquerda
        self.vertical_esquerda_layout = QVBoxLayout()
        self.vertical_esquerda_layout.addWidget(self.imagem_label)
        self.vertical_esquerda_layout.addWidget(self.codigo_produto_label)
        

        self.coluna_esquerda_label = QLabel()
        self.coluna_esquerda_label.setStyleSheet("QLabel{background-color: #FF0000}")

        # adicionar o layout vertical da esquerda à coluna da esquerda
        self.coluna_esquerda_label.setLayout(self.vertical_esquerda_layout)


        self.coluna_direita_label = QLabel()
        self.coluna_direita_label.setStyleSheet("QLabel{background-color: #000000}")

        self.horizontal_layout = QHBoxLayout()
        # ------------Adicionar a coluna da esquerda no layout horizontal-------------------
        self.horizontal_layout.addWidget(self.coluna_esquerda_label)
        # ------------Adicionar a coluna da direita no layout horizontal-------------------
        self.horizontal_layout.addWidget(self.coluna_direita_label)


        # adicionar o layout horizontal na tela
        self.setLayout(self.horizontal_layout)

app = QApplication(sys.argv)
janela = Caixa2()
janela.show()
app.exec_()




 
 