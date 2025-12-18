from PyQt6.QtCore import QThread, pyqtSignal
import yt_dlp
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse


class DownloadWorker(QThread):
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished = pyqtSignal()
    error = pyqtSignal(str)

    def __init__(self, url, titulo, formato, output_dir="./downloads"):
        super().__init__()
        self.url = url
        self.titulo = titulo
        self.formato = formato
        self.output_dir = output_dir

    def clean_url(self, url):
        parsed = urlparse(url)
        qs = parse_qs(parsed.query)
        list_id = qs.get("list", [None])[0]
        if list_id and list_id.startswith("RD"):
            qs.pop("list", None)
            qs.pop("start_radio", None)
        return urlunparse(parsed._replace(query=urlencode(qs, doseq=True)))

    def progress_hook(self, d):
        if d["status"] == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate")
            downloaded = d.get("downloaded_bytes", 0)
            if total:
                percent = int(downloaded / total * 100)
                self.progress.emit(percent)
        elif d["status"] == "finished":
            self.status.emit("Processando arquivo...")

    def run(self):
        try:
            clean_url = self.clean_url(self.url)

            ydl_opts = {
                "progress_hooks": [self.progress_hook],
                "quiet": True,
                "ignoreerrors": True,
            }

            if self.formato == "mp3":
                ydl_opts.update({
                    "format": "bestaudio/best",
                    "postprocessors": [{
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                    }],
                    "outtmpl": f"{self.output_dir}/%(title)s.%(ext)s",
                })
            else:  # mp4
                ydl_opts.update({
                    "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4",
                    "merge_output_format": "mp4",
                    "outtmpl": f"{self.output_dir}/%(title)s.%(ext)s",
                })

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([clean_url])

            self.progress.emit(100)
            self.finished.emit()

        except Exception as e:
            self.error.emit(str(e))
