#!/usr/bin/env python3
import argparse
import sys
import os
import shutil

try:
    import yt_dlp
except ImportError:
    print("yt-dlp не установлен. Установи его командой:")
    print("pip install yt-dlp")
    sys.exit(1)


def download_vod(url: str, quality: str = "best", output_dir: str = "."):
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s [%(id)s].%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": False,
        "no_warnings": False,
        "retries": 30,
        "fragment_retries": 30,
        "concurrent_fragment_downloads": 32,
        "http_chunk_size": 10485760,
        "buffersize": 1024 * 256,
        "ignoreerrors": False,
        "hls_use_mpegts": True,
        "noprogress": False,
        "force_ipv4": True,
    }

    # Если установлен aria2c — используем его (значительно быстрее)
    if shutil.which("aria2c"):
        ydl_opts.update({
            "external_downloader": "aria2c",
            "external_downloader_args": {
                "aria2c": [
                    "-x", "16",
                    "-s", "16",
                    "-k", "1M",
                    "--max-tries=10",
                    "--retry-wait=2",
                    "--file-allocation=none",
                ]
            },
        })
        print("Используется aria2c для максимальной скорости")

    if quality and quality != "best":
        ydl_opts["format"] = f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]"

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get("title", "video")
            print(f"Скачиваю: {title}")
            ydl.download([url])
            print("Готово.")
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Скачивание завершённых стримов (VOD) с Twitch"
    )
    parser.add_argument("url", help="Ссылка на VOD (https://www.twitch.tv/videos/...)")
    parser.add_argument(
        "-q", "--quality",
        default="best",
        help="Качество: best, 1080, 720, 480, 360 (по умолчанию best)"
    )
    parser.add_argument(
        "-o", "--output",
        default=".",
        help="Папка для сохранения (по умолчанию текущая)"
    )

    args = parser.parse_args()

    if "twitch.tv" not in args.url:
        print("Это не похоже на ссылку на Twitch VOD.")
        sys.exit(1)

    download_vod(args.url, args.quality, args.output)


if __name__ == "__main__":
    main()
