# 🚨 Crypto Alert Bot

Telegram-бот для отслеживания цены криптовалюты Bitcoin.

## 🔥 Возможности:
- 💰 Проверка текущей цены BTC в реальном времени
- 🔔 Установка алертов (уведомлений при достижении цены)
- 💾 Хранение подписок в базе данных SQLite
- 🌐 Использует бесплатный API CoinGecko (не требует ключа)

## 📋 Команды:
- `/start` - Запуск бота и помощь
- `/price` - Узнать текущую цену BTC
- `/set <цена>` - Установить алерт (пример: `/set 75000`)

## 🚀 Установка и запуск:

1. Клонируйте репозиторий:
```bash
git clone https://github.com/Tokihashi/crypto-alert-bot.git
cd crypto-alert-bot

2. Установите зависимости:
pip install requests pyTelegramBotAPI

3. Получите токен бота у @BotFather в Telegram
4. Вставьте токен в main.py (BOT_TOKEN = "ваш_токен")

🛠 Технологии:
Python 3.11+
pyTelegramBotAPI
requests
SQLite

Автор: Tokihashi