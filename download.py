#!/usr/bin/env python3
"""
Twitch VOD Downloader
Улучшенный скрипт для скачивания завершённых стримов (VOD) с Twitch.
Работает на Windows, Linux, macOS и Android (Termux).
Требует: yt-dlp, aria2c (рекомендуется)
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("yt-dlp не установлен.")
    print("Установи командой: pip install -U yt-dlp")
    sys.exit(1)


def get_aria2_args(connections: int = 16) -> list:
    """Аргументы для aria2c, оптимизированные под Twitch HLS."""
    return [
        "-x", str(connections),
        "-s", str(connections),
        "-k", "1M",
        "--max-tries=15",
        "--retry-wait=3",
        "--file-allocation=none",
        "--auto-file-renaming=false",
        "--allow-overwrite=true",
        "--console-log-level=warn",
        "--summary-interval=0",
        "--download-result=hide",
    ]


def build_ydl_opts(
    quality: str,
    output_dir: str,
    concurrent: int,
    use_aria2: bool,
    aria2_connections: int,
) -> dict:
    """Собирает опции для yt-dlp."""

    if quality == "best":
        fmt = "bestvideo+bestaudio/best"
    else:
        fmt = f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]"

    ydl_opts = {
        "format": fmt,
        "outtmpl": os.path.join(output_dir, "%(uploader)s - %(title)s [%(id)s].%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "retries": 20,
        "fragment_retries": 25,
        "skip_unavailable_fragments": False,
        "ignoreerrors": False,
        "hls_use_mpegts": True,
        "http_chunk_size": 10 * 1024 * 1024,
        "buffersize": 1024 * 256,
        "force_ipv4": True,
        "quiet": False,
        "no_warnings": False,
        "noprogress": False,
    }

    if use_aria2 and shutil.which("aria2c"):
        ydl_opts["external_downloader"] = "aria2c"
        ydl_opts["external_downloader_args"] = {
            "aria2c": get_aria2_args(aria2_connections)
        }
        ydl_opts["concurrent_fragment_downloads"] = 1
        print(f"[+] Используется aria2c ({aria2_connections} соединений)")
    else:
        ydl_opts["concurrent_fragment_downloads"] = concurrent
        if use_aria2:
            print("[!] aria2c не найден в PATH, используется встроенный downloader")
        print(f"[+] concurrent_fragment_downloads = {concurrent}")

    return ydl_opts


def download_vod(
    url: str,
    quality: str = "best",
    output_dir: str = ".",
    concurrent: int = 8,
    aria2_connections: int = 16,
    use_aria2: bool = True,
):
    output_dir = str(Path(output_dir).expanduser().resolve())
    os.makedirs(output_dir, exist_ok=True)

    ydl_opts = build_ydl_opts(
        quality=quality,
        output_dir=output_dir,
        concurrent=concurrent,
        use_aria2=use_aria2,
        aria2_connections=aria2_connections,
    )

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("[*] Получаю информацию о видео...")
            info = ydl.extract_info(url, download=False)

            title = info.get("title", "Без названия")
            uploader = info.get("uploader", "unknown")
            duration = info.get("duration")
            if duration:
                hours = duration // 3600
                minutes = (duration % 3600) // 60
                duration_str = f"{hours}ч {minutes}м" if hours else f"{minutes}м"
            else:
                duration_str = "?"

            print(f"[*] Стример : {uploader}")
            print(f"[*] Название: {title}")
            print(f"[*] Длительность: {duration_str}")
            print(f"[*] Качество: {quality}")
            print("-" * 50)

            ydl.download([url])
            print("\n[✓] Готово!")

    except yt_dlp.utils.DownloadError as e:
        print(f"\n[!] Ошибка скачивания: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[!] Неожиданная ошибка: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Скачивание завершённых стримов (VOD) с Twitch",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры:
  python download.py "https://www.twitch.tv/videos/1234567890"
  python download.py "ссылка" -q 720
  python download.py "ссылка" -q 1080 -o ~/Videos/Twitch
  python download.py "ссылка" --no-aria2 -c 12
  python download.py "ссылка" --aria2-conn 8
        """,
    )

    parser.add_argument("url", help="Ссылка на VOD (https://www.twitch.tv/videos/...)")
    parser.add_argument(
        "-q", "--quality",
        default="best",
        choices=["best", "1080", "720", "480", "360"],
        help="Качество (по умолчанию: best)",
    )
    parser.add_argument(
        "-o", "--output",
        default=".",
        help="Папка для сохранения (по умолчанию: текущая)",
    )
    parser.add_argument(
        "-c", "--concurrent",
        type=int,
        default=8,
        help="Количество одновременных фрагментов (только без aria2, по умолчанию 8)",
    )
    parser.add_argument(
        "--aria2-conn",
        type=int,
        default=16,
        help="Количество соединений aria2c (по умолчанию 16)",
    )
    parser.add_argument(
        "--no-aria2",
        action="store_true",
        help="Не использовать aria2c, даже если он установлен",
    )

    args = parser.parse_args()

    if "twitch.tv" not in args.url.lower():
        print("[!] Это не похоже на ссылку на Twitch.")
        sys.exit(1)

    download_vod(
        url=args.url,
        quality=args.quality,
        output_dir=args.output,
        concurrent=args.concurrent,
        aria2_connections=args.aria2_conn,
        use_aria2=not args.no_aria2,
    )


if __name__ == "__main__":
    main()
