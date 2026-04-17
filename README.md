# vk-to-telegram-bot

A project for forwarding messages from VK to Telegram.

## Stack

- Python
- FastAPI
- aiogram
- vkbottle
- SQLAlchemy
- SQLite

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run

```bash
uvicorn app.main:app --reload
```