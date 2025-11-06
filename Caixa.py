import sys
import webbrowser
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QComboBox, QVBoxLayout, QHBoxLayout, QPushButton,  QTableWidgetItem, QTableWidget, QMessageBox, QInputDialog

class Caixa(QWidget):

 
 
       
        
    def __init__(self):
        super().__init__()


        # variáveis para descer e adicionar a cada item que vamos adicionando na tabela
        self.total = 0.0
        self.linha = 0

        # ------Criando a janela--------------------------
        self.setWindowTitle("Caixa")
        self.setGeometry(50,50,1200,800)
        self.setFixedSize(1200,800)
        self.setWindowIcon(QIcon(".venv/icon.png"))
        # -------------------------------------------------

        # Criar os elementos que irão para a coluna da esquerda
        # criar uma label para adicionar uma imagem e depois adicionar 
        # a coluna da esquerda
        self.imagem_label = QLabel()
        self.imagem_label.setPixmap(QPixmap(".venv/logo5.jpg"))
        self.imagem_label.setScaledContents(True)
        self.imagem_label.setFixedSize(570,300)
        # ---------------------------------------------------

        # ---------------Criando as caixinhas----------------
        self.codigo_produto_label = QLabel("Código do Produto:")
        # ------Essa string define que o tamanho da fonte----
        self.codigo_produto_label.setStyleSheet("QLabel{font-size:15pt; color: #FFFFFF}")
        # --------------Criando a parte editável--------------
        self.codigo_produto_edit = QLineEdit()
        self.codigo_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        # Define a altura fixa do componente ele terá sempre 80 pixels de altura
        self.codigo_produto_edit.setFixedHeight(20)
        # -----------------------------------------------------

        self.nome_produto_label = QLabel("Nome do Produto:")
        self.nome_produto_label.setStyleSheet("QLabel{font-size:15pt; color: #FFFFFF}")

        self.nome_produto_edit = QLineEdit()
        self.nome_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.nome_produto_edit.setFixedHeight(20)
        # -----------------------------------------------------

        self.descricao_produto_label = QLabel("Descrição do Produto:")
        self.descricao_produto_label.setStyleSheet("QLabel{font-size:15pt; color: #FFFFFF}")

        self.descricao_produto_edit = QLineEdit()
        self.descricao_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.descricao_produto_edit.setFixedHeight(60)
        # ----------------------------------------------------

        self.quantidade_produto_label = QLabel("Quantidade do Produto:")
        self.quantidade_produto_label.setStyleSheet("QLabel{font-size:15pt; color: #FFFFFF}")

        self.quantidade_produto_edit = QLineEdit()
        self.quantidade_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.quantidade_produto_edit.setFixedHeight(20)
        # ----------------------------------------------------

        self.preco_produto_label = QLabel("Preço do Produto:")
        self.preco_produto_label.setStyleSheet("QLabel{font-size:15pt; color: #FFFFFF}")

        self.preco_produto_edit = QLineEdit()
        self.preco_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.preco_produto_edit.setFixedHeight(20)
        # ----------------------------------------------------

        self.sub_total_produto_label = QLabel("Sub Total do Produto:")
        self.sub_total_produto_label.setStyleSheet("QLabel{font-size:15pt; color: #FFFFFF}")

        self.sub_total_produto_edit = QLineEdit("Tecle F2 para calcular o subtotal")

        # -----------Desabilitar a caixa do subtotal----------
        self.sub_total_produto_edit.setEnabled(False)
        # ----------------------------------------------------
        self.sub_total_produto_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.sub_total_produto_edit.setFixedHeight(60)
        # ----------------------------------------------------

        # Adicionar os elementos que ficarão ao lado direito 
        #a um layout vertical que será da coluna direita
        self.vertical_direito_layout = QVBoxLayout()

        # --------------------Tabela do Lado direito--------------
        self.tabela = QTableWidget()
        
        self.tabela.setColumnCount(5)
        self.tabela.setRowCount(5)
        colunas = ["Código", "produto", "Quantidade", "Preço", "Sub Total"]

        self.tabela.setHorizontalHeaderLabels(colunas) #Isso é o que vai fazer aparecer os que eu escrevi em colunas
        self.tabela.setStyleSheet("QTableWidget{ backgroud: #9c5e2e}")
        # -------------------------------------------------------

        self.total_pagar_label = QLabel("Total a Pagar")
        self.total_pagar_label.setStyleSheet("QLabel{font-size:15pt; color: #000000}")


        self.total_pagar_edit = QLineEdit("0,00")
        self.total_pagar_edit.setStyleSheet("QLineEdit{font-size:15pt}")
        self.total_pagar_edit.setFixedHeight(80)
        # -----------------------------------------------------





        # Adicionar os elementos que ficarão ao lado esquerdo 
        #a um layout vertical que será da coluna esquerda
        self.vertical_esquerda_layout = QVBoxLayout()
        self.vertical_esquerda_layout.addWidget(self.imagem_label)
        self.vertical_esquerda_layout.addWidget(self.codigo_produto_label)
        self.vertical_esquerda_layout.addWidget(self.codigo_produto_edit)
        self.vertical_esquerda_layout.addWidget(self.nome_produto_label)
        self.vertical_esquerda_layout.addWidget(self.nome_produto_edit)
        self.vertical_esquerda_layout.addWidget(self.descricao_produto_label)
        self.vertical_esquerda_layout.addWidget(self.descricao_produto_edit)
        self.vertical_esquerda_layout.addWidget(self.quantidade_produto_label)
        self.vertical_esquerda_layout.addWidget(self.quantidade_produto_edit)
        self.vertical_esquerda_layout.addWidget(self.preco_produto_label)
        self.vertical_esquerda_layout.addWidget(self.preco_produto_edit)
        self.vertical_esquerda_layout.addWidget(self.sub_total_produto_label)
        self.vertical_esquerda_layout.addWidget(self.sub_total_produto_edit)
        self.vertical_direito_layout.addWidget(self.tabela)
        self.vertical_direito_layout.addWidget(self.total_pagar_label)
        self.vertical_direito_layout.addWidget(self.total_pagar_edit)
        # -------------------------------------------------




        
        # ---------------Lado esquerdo----------------------
        self.esquerda_label = QLabel()
        self.esquerda_label.setStyleSheet("QLabel{background-color: #80471c}")
        # --------------------------------------------------

        # ---Adicionando layout vertical ao lado esquerdo---
        self.esquerda_label.setLayout(self.vertical_esquerda_layout)
        

        # --------------------------Lado Direito------------
        self.direita_label = QLabel()
        # self.direita_label.setStyleSheet("QLabel{background-color: #000000}")
        self.direita_label.setFixedSize(600,800)
        # --------------------------------------------------

        # ---Adicionando layout vertical ao lado direito---
        self.direita_label.setLayout(self.vertical_direito_layout)

        
        # ----------------Criando a separação----------------
        # ---------------Primeiro a gente cria a tela em 
        # horizontal para depois criar a separação------------

        self.horizontal_layout = QHBoxLayout()

        # ----------Adicionando os lados-----------------------
        self.horizontal_layout.addWidget(self.esquerda_label)
        self.horizontal_layout.addWidget(self.direita_label)
        self.setLayout(self.horizontal_layout)
        # -----------------------------------------------------

        # keyPressEvent usado para quando a pessoa apertar uma tecla ele faz uma função
        # CapturaTecla não funciona, precisamos criar uma função
        self.keyPressEvent = self.capturaTecla

    # --------------função da capturaTecla----------------------
    # ---------------o *e* é uma variável-----------------------
    def capturaTecla(self, e):

        if(e.key()==Qt.Key_F2):
            # --↓self.quantidade_produto_edit.text o text é pq ele pega o texto da caixinha↓--
            # print(self.quantidade_produto_edit.text())
            # print(self.preco_produto_edit.text())
            # --------↓ convertendo as quantidades em números e já fazer a conta ↓--------------
            # print(float(self.quantidade_produto_edit.text()) * float(self.preco_produto_edit.text()))

            # convertendo as quantidades que estão em números em text(str)
            self.sub_total_produto_edit.setText(str(float(self.quantidade_produto_edit.text())*float(self.preco_produto_edit.text())))
             
        elif(e.key()==Qt.Key_F3):
            # ----------capturar as informações----------
            print(self.codigo_produto_edit.text())
            self.tabela.setItem(self.linha,0, QTableWidgetItem(self.codigo_produto_edit.text()))

            print(self.nome_produto_edit.text())
            self.tabela.setItem(self.linha,1, QTableWidgetItem(self.nome_produto_edit.text()))

            print(self.quantidade_produto_edit.text())
            self.tabela.setItem(self.linha,2, QTableWidgetItem(self.quantidade_produto_edit.text()))


            print(self.preco_produto_edit.text())
            self.tabela.setItem(self.linha,3, QTableWidgetItem(self.preco_produto_edit.text()))

            print(self.sub_total_produto_edit.text())
            self.tabela.setItem(self.linha,4, QTableWidgetItem(self.sub_total_produto_edit.text()))

            self.linha = self.linha + 1
            self.total = self.total + float(self.sub_total_produto_edit.text())

            self.total_pagar_edit.setText(str(self.total))



        elif(e.key()==Qt.Key_F4):
            op =QMessageBox.question(self,"Pagamento","Deseja efetuar o pagamento?")
            if op == QMessageBox.Yes:
                rs,ok = QInputDialog().getText(self,"Forma Pagamento","Escolha uma forma de Pagamento:\n1 -Pix\n2 -Cartão de crédito\n3 -Cartão de débito\n4 -Dinheiro\n5 -Voucher\n")
                if ok:
                    #  vamos criar uma lista(array) para guardar todos os dados da tabela
                    #  para criar uma nota fiscal
                    dados = []
                    for linha in range(self.tabela.rowCount()):
                        # dados que vou capturar das linhas completos
                        dados_linha = []
                            # para capturar os dados eu preciso entrar na coluna
                        for coluna in range(self.tabela.columnCount()):
                                # capturando um item por vez 
                            item = self.tabela.item(linha,coluna)
                            if item:
                                dados_linha.append(item.text())
                            else:
                                break
                              # dados_linha.append("")
                            # dados_linha precisamos jogar em dados []
                        dados.append(dados_linha)


                    nota = """
                            <html>
                            <head>
                            <title> Nota Fiscal </title>
                            <style>
                                body {
                                text-align:center
                                }
                                table {
                                margin-left:auto;
                                margin-right:auto;
                                border:5px solid orange;
                                }
                            </style>
                            </head>
                            <body>
                            <h1>Nota Fiscal de Compra</h1>
                            <table>
                            <tr>
                                <th> Código</th>
                                <th>Descrição</th>
                                <th>Quantidade</th>
                                <th>Preço</th>
                                <th>Preço Total</th>
                            </tr>
                    """
                    # entrar na primeira linha
                    for lin in dados:
                        # colocar as infromações dentro do tr
                        nota = nota + "<tr>"
                        # pega uma coluna por vez dentro da linha
                        for col in lin:
                            #  pegar a primeira coluna 
                            nota = nota + "<td>"+col+"</td>"
                        nota = nota + "</tr>"
                    nota = nota + """
                            <tr>
                            </tr>
                            </table>
                            </body>
                            </html>
                        """
                    arq = open("nota.html","w")
                    arq.write(nota)
                    arq.close()
                    webbrowser.open("nota.html")
                else:
                
                    print(dados)



           
       




app = QApplication(sys.argv)
janela = Caixa()
janela.show()
app.exec_()      
self.horizontal_layout.addWidget()