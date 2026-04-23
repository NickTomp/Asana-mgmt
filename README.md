# asana-mgmt
scripts for asana

# Asana Auto Cleaner 🧹

Python + Docker сервис для автоматического удаления завершённых задач в Asana.

---

## ⚙️ Что делает проект

- Подключается к Asana API
- Читает список проектов из `projects.txt`
- Находит завершённые задачи
- Удаляет их автоматически
- Пишет логи в файл и в консоль
- Запускается по расписанию (раз в X часов)

---

## 🧱 Стек

- Python 3.11
- Requests
- Docker
- Docker Compose

---

## 🔐 Переменные окружения

Создай файл `.env`:

```env
ASANA_TOKEN=your_asana_token
INTERVAL_HOURS=6
```

## 📦 Установка и запуск
1. Клонировать проект
git clone <repo_url>
cd asana-mgmt
2. Создать папку для логов
mkdir logs
3. Создать projects.txt и поместить туда id проектов по одному в строке
4. Создать .env
5. Запуск через Docker Compose
docker compose up -d --build


## ⏱ Расписание запуска

Скрипт выполняется каждые:

INTERVAL_HOURS (по умолчанию 24 часа)

Пример:

6 → каждые 6 часов
1 → каждый час
24 → раз в день

📄 Логи

Логи сохраняются в:
logs/run.log

# by i_Fvd@NickTomp 2026