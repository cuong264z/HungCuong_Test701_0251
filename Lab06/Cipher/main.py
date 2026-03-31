import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.transposition import Ui_MainWindow
from ui.transposition_cipher import TranspositionCipher

class MainApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.cipher = TranspositionCipher()
        
        # Kết nối button với hàm xử lý
        self.btnencrypt.clicked.connect(self.encrypt_message)
        self.btndecrypt.clicked.connect(self.decrypt_message)
        
    def encrypt_message(self):
        try:
            plain_text = self.txtplaintext.toPlainText()
            key = int(self.txtkey.toPlainText())
            
            if not plain_text:
                QMessageBox.warning(self, "Warning", "Nhập plain text!")
                return
            
            encrypted = self.cipher.encrypt(plain_text, key)
            self.txtciphertext.setPlainText(encrypted)
            
        except ValueError:
            QMessageBox.warning(self, "Error", "Key phải là số!")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
        
    def decrypt_message(self):
        try:
            cipher_text = self.txtciphertext.toPlainText()
            key = int(self.txtkey.toPlainText())
            
            if not cipher_text:
                QMessageBox.warning(self, "Warning", "Nhập ciphertext!")
                return
            
            decrypted = self.cipher.decrypt(cipher_text, key)
            self.txtplaintext.setPlainText(decrypted)
            
        except ValueError:
            QMessageBox.warning(self, "Warning", "Key phải là số!")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec_())