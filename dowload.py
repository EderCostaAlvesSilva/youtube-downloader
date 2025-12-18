import yt_dlp
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

VIDEO_DIR = "./video"
AUDIO_DIR = "./audio"


def clean_youtube_url(url: str) -> tuple[str, bool]:
    parsed = urlparse(url)
    qs = parse_qs(parsed.query)

    list_id = qs.get("list", [None])[0]

    if list_id and list_id.startswith("RD"):
        qs.pop("list", None)
        qs.pop("start_radio", None)
        is_playlist = False
    else:
        is_playlist = bool(list_id)

    new_query = urlencode(qs, doseq=True)
    clean_url = urlunparse(parsed._replace(query=new_query))

    return clean_url, is_playlist


def start_download(url: str, titulo: str, formato: str):
    clean_url, is_playlist = clean_youtube_url(url)

    ydl_opts = {
        "ignoreerrors": True,
        "continuedl": True,
    }

    if formato == "mp3":
        ydl_opts.update({
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
            "outtmpl": f"{AUDIO_DIR}/{titulo or '%(title)s'}.%(ext)s",
        })
    else:
        ydl_opts.update({
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
            "outtmpl": f"{VIDEO_DIR}/{titulo or '%(title)s'}.%(ext)s",
        })

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([clean_url])
