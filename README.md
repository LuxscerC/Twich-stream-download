# Twich-stream_download

Скрипт для скачивания завершённых стримов (VOD) с Twitch.

Работает на Windows, Linux, macOS и Android (через Termux).

## Установка

```bash
pip install -r requirements.txt
```

## Использование

```bash
python download.py "https://www.twitch.tv/videos/XXXXXXXX"
```

С указанием качества:

```bash
python download.py "ссылка" -q 720
```

Доступные качества: `best`, `1080`, `720`, `480`, `360`

Чтобы сохранить файл в нужную папку:

```bash
python download.py "ссылка" -o /путь/к/папке
```

## Android (Termux)

```bash
pkg update && pkg install python
pip install yt-dlp
```

После этого просто запустите `download.py`.

## Важно

- Работает только с завершёнными стримами (VOD)
- Живые трансляции не скачивает
