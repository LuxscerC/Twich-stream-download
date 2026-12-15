#!/usr/bin/env python3
"""
Twitch VOD Downloader
Скачивает завершённые стримы (VOD) с Twitch.
"""

import argparse
import sys
from pathlib import Path

try:
    import yt_dlp
    from rich.console import Console
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, DownloadColumn, TransferSpeedColumn
except ImportError:
    print("Ошибка: не установлены зависимости.")
    print("Выполни: pip install -r requirements.txt")
    sys.exit(1)


console = Console()


def download_vod(url: str, quality: str = "best", output_dir: str = "."):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Формат качества для yt-dlp
    if quality == "best":
        format_str = "bestvideo+bestaudio/best"
    elif quality == "worst":
        format_str = "worstvideo+worstaudio/worst"
    else:
        # Например 720, 1080 и т.д.
        format_str = f"bestvideo[height<={quality}]+bestaudio/best[height<={quality}]"

    ydl_opts = {
        "format": format_str,
        "outtmpl": str(output_path / "%(uploader)s - %(title)s [%(id)s].%(ext)s"),
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "progress_hooks": [progress_hook],
    }

    console.print(f"\n[bold cyan]Скачиваю VOD...[/bold cyan]")
    console.print(f"[dim]URL:[/dim] {url}")
    console.print(f"[dim]Качество:[/dim] {quality}")
    console.print(f"[dim]Папка:[/dim] {output_path.resolve()}\n")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get("title", "Без названия")
            console.print(f"\n[bold green]✓ Готово![/bold green] {title}")
    except Exception as e:
        console.print(f"\n[bold red]Ошибка:[/bold red] {e}")
        sys.exit(1)


def progress_hook(d):
    if d["status"] == "downloading":
        total = d.get("total_bytes") or d.get("total_bytes_estimate")
        downloaded = d.get("downloaded_bytes", 0)
        if total:
            percent = downloaded / total * 100
            speed = d.get("speed")
            speed_str = f"{speed / 1024 / 1024:.1f} MB/s" if speed else "?"
            console.print(
                f"[cyan]Скачивание:[/cyan] {percent:5.1f}%  |  {speed_str}",
                end="\r",
            )
    elif d["status"] == "finished":
        console.print("\n[green]Файл скачан, объединяю потоки...[/green]")


def main():
    parser = argparse.ArgumentParser(
        description="Скачивание завершённых стримов (VOD) с Twitch"
    )
    parser.add_argument("url", help="Ссылка на VOD (https://www.twitch.tv/videos/...)")
    parser.add_argument(
        "-q", "--quality",
        default="best",
        help="Качество: best, 1080, 720, 480, 360, worst (по умолчанию: best)"
    )
    parser.add_argument(
        "-o", "--output",
        default=".",
        help="Папка для сохранения (по умолчанию: текущая)"
    )

    args = parser.parse_args()

    if "twitch.tv" not in args.url:
        console.print("[bold red]Ошибка:[/bold red] Это не похоже на ссылку Twitch.")
        sys.exit(1)

    download_vod(args.url, args.quality, args.output)


if __name__ == "__main__":
    main()