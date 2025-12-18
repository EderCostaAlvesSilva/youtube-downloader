import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from qt_material import apply_stylesheet
from frame_ui import Ui_MainWindow
from worker import DownloadWorker


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Conectar botão
        self.btn_down.clicked.connect(self.baixar)
        self.progressBar.setVisible(True)
        self.progressBar.setVisible(False)

    def baixar(self):
        url = self.txt_link.text()
        titulo = self.txt_titulo.text()
        formato = "mp3" if self.rd_mp3.isChecked() else "mp4"

        self.progressBar.setValue(0)
        self.statusbar.showMessage("Iniciando download...")

        # Thread para download
        self.worker = DownloadWorker(url, titulo, formato)
        self.worker.progress.connect(self.progressBar.setValue)
        self.worker.status.connect(self.statusbar.showMessage)
        self.worker.finished.connect(self.download_finalizado)
        self.worker.error.connect(self.download_erro)
        self.worker.start()

    def download_finalizado(self):
        self.statusbar.showMessage("Download finalizado ✅")
        self.progressBar.setValue(100)

    def download_erro(self, msg):
        self.statusbar.showMessage(f"Erro: {msg}")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    apply_stylesheet(app, theme="light_blue.xml")

    window = MainWindow()
    window.show()
    sys.exit(app.exec())
