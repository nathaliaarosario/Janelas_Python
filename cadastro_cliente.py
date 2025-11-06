import sys
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QComboBox, QVBoxLayout, QHBoxLayout, QPushButton

class CadastroClientes(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Cadastro de clientes")
        self.setGeometry(50,50,1200,800)
        self.setFixedSize(1200,800)

        self.setWindowIcon(QIcon(".venv/catt.png"))

        self.horizontal_layout = QHBoxLayout()
        self.esquerda_label = QLabel()
        self.esquerda_label.setPixmap(QPixmap(".venv/paris.jpg"))
        self.esquerda_label.setFixedWidth(600)
        self.esquerda_label.setScaledContents(True)

        self.direita_label = QLabel()
        self.direita_label.setFixedWidth(600)
        self.direita_label.setStyleSheet("QLabel{background-color: #C5A681}")

        self.vertical_layout = QVBoxLayout()
        self.titulo_label = QLabel("Cadastro de Clientes")
        self.titulo_label.setStyleSheet("QLabel{font-family: Centaur; font-weight:bold; font-size:20pt; color:#000000}")
        self.vertical_layout.addWidget(self.titulo_label)

        # ----------------Nome do Cliente----------------
        self.nome_label = QLabel("Nome Completo")
        self.nome_label.setStyleSheet("QLabel{font-family: Centaur;  font-size:15pt}")

        self.nome_edit = QLineEdit()
        self.nome_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        
        self.vertical_layout.addWidget(self.nome_label)
        self.vertical_layout.addWidget(self.nome_edit)
        # --------------Fim do Nome do Cliente------------------

        # -----------------E-mail do Cliente---------------------
        self.email_label = QLabel("E-mail")
        self.email_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")
        
        self.email_edit = QLineEdit()
        self.email_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        
        self.vertical_layout.addWidget(self.email_label)
        self.vertical_layout.addWidget(self.email_edit)
        # --------------Fim do E-mail do Cliente---------------------
        
        #-------------Telefone do Cliente---------------------------
        self.telefone_label = QLabel("Seu Telefone")
        self.telefone_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.telefone_edit = QLineEdit()
        self.telefone_edit.setStyleSheet("QLineEdit{font-size:15pt}")

        self.vertical_layout.addWidget(self.telefone_label)
        self.vertical_layout.addWidget(self.telefone_edit)
        #-----------------Fim do Telefone do Cliente--------------------

        #-----------------CPF do Cliente---------------------------------
        self.CPF_label = QLabel("Seu CPF")
        self.CPF_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.CPF_edit = QLineEdit()
        self.CPF_edit.setStyleSheet("QLineEdit{font-size:15pt}")

        self.vertical_layout.addWidget(self.CPF_label)
        self.vertical_layout.addWidget(self.CPF_edit)
        #-------------------Fim do CPF---------------------------------

        #-----------------Data de Nacimento-------------------------
        self.data_label = QLabel("Sua Data de Nacimento")
        self.data_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.data_edit = QLineEdit()
        self.data_edit.setStyleSheet("QLineEdit{font-size:15pt}")

        self.vertical_layout.addWidget(self.data_label)
        self.vertical_layout.addWidget(self.data_edit)
        #-----------------Fim da Data de Nacimento---------------------------------------

        # ----------------Endereço do Cliente---------------------------------------------
        self.endereco_label = QLabel("Seu endereço")
        self.endereco_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.endereco_edit = QLineEdit()
        self.endereco_edit.setStyleSheet("QLineEdit{font-size:15pt}")

        self.vertical_layout.addWidget(self.endereco_label)
        self.vertical_layout.addWidget(self.endereco_edit)

        #---------------------Fim do Endereço ------------------------------------------------


        #--------------------------Box de Sexo---------------------------------------
        self.genero_label = QLabel("Coloque o seu Sexo")
        self.genero_label.setStyleSheet("QLabel{font-family: Centaur; font-size:15pt}")

        self.genero_combro = QComboBox()
        self.genero_combro.setStyleSheet("QComboBox{font-size:15pt}")
        self.genero_combro.addItem("Feminino")
        self.genero_combro.addItem("Masculino")
        self.genero_combro.addItem("Prefiro não informar")

        self.vertical_layout.addWidget(self.genero_label)
        self.vertical_layout.addWidget(self.genero_combro)
        #------------------------Fim do Box------------------------------------------------

        #------------------------Botão gravar-----------------------------------------------
        self.gravar_Button = QPushButton("Gravar")
        self.gravar_Button.setStyleSheet("QPushButton{font-family: Centaur; font-size:15pt; background-color: #7E6A52; color: white}")

        self.gravar_Button.clicked.connect(self.gravar)

        self.vertical_layout.addWidget(self.gravar_Button)

        #-------------------------Fim do Botão---------------------------------------------

        #---------------------O lado onde fica o cadastro-----------------------------------
        self.direita_label.setLayout(self.vertical_layout)
        #-------------------Fim do lado do cadastro-----------------------------------------


        #-------------------------Onde vai ficar ods lados -------------------------------
        self.horizontal_layout.addWidget(self.esquerda_label)
        self.horizontal_layout.addWidget(self.direita_label)
        #----------------------------fim -------------------------------------------------

    
        
        self.setLayout(self.horizontal_layout)

    
    #----------def de gravar ---------------------------------
    def gravar(self):
        arquivo = open("Cliente_cadastro.txt","a", encoding="utf8")

        arquivo.write(f"Nome Completo:{self.nome_edit.text()}\n")
        arquivo.write(f"Email:{self.email_edit.text()}\n")
        arquivo.write(f"Seu telefone:{self.telefone_edit.text()}\n")
        arquivo.write(f"Seu CPF:{self.CPF_edit.text()}\n")
        arquivo.write(f"Data de nacimento:{self.data_edit.text()}\n")
        arquivo.write(f"Endereço:{self.endereco_edit.text()}\n")
        arquivo.write(f"sexo:{self.genero_combro.currentText()}\n")
        arquivo.write("\n-------------------------------------------------\n")        
        arquivo.close()
    #--------------------------fim---------------------------------------------


app = QApplication(sys.argv)
janela = CadastroClientes()
janela.show()
app.exec_()