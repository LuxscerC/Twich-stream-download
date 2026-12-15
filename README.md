# Twich-stream-download

Скрипт для скачивания завершённых стримов (VOD) с Twitch.

Работает на Windows, Linux, macOS и Android (через Termux).

---

## Установка на компьютер (Windows / Linux / macOS)

1. Установите Python (если ещё не установлен) — скачать можно с [python.org](https://www.python.org/downloads/)
2. Скачайте этот репозиторий (кнопка Code → Download ZIP) или клонируйте его
3. Откройте терминал / командную строку в папке с проектом
4. Установите зависимости:

```bash
pip install -r requirements.txt
```

---

## Как скачивать стримы (на компьютере)

Откройте терминал в папке с проектом и введите:

```bash
python download.py "ссылка_на_vod"
```

**Пример:**
```bash
python download.py "https://www.twitch.tv/videos/1234567890"
```

### Дополнительные параметры

Скачать в определённом качестве:
```bash
python download.py "ссылка" -q 720
```

Доступные качества: `best`, `1080`, `720`, `480`, `360`

Сохранить файл в нужную папку:
```bash
python download.py "ссылка" -o C:\Videos
```

---

## Установка и использование на Android (Termux)

### Шаг 1. Установите Termux
- Скачайте Termux с **F-Droid** (рекомендуется)  
  или из Google Play

### Шаг 2. Обновите Termux и установите Python
Откройте Termux и по очереди введите команды:

```bash
pkg update && pkg upgrade
```

```bash
pkg install python git
```

### Шаг 3. Скачайте этот проект
```bash
git clone https://github.com/LuxscerC/Twich-stream-download.git
```

### Шаг 4. Перейдите в папку проекта
```bash
cd Twich-stream-download
```

### Шаг 5. Установите зависимости
```bash
pip install -r requirements.txt
```

### Шаг 6. Скачивайте стримы
```bash
python download.py "ссылка_на_vod"
```

**Пример:**
```bash
python download.py "https://www.twitch.tv/videos/1234567890"
```

Видео сохранится в папку проекта.

---

## Важно
- Если не работает, напишите: ```git pull```
- 
- Работает **только** с завершёнными стримами (VOD)
- Живые трансляции скачать нельзя
- Нужен стабильный интернет
