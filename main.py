from email.mime import message

import requests
import sqlite3
import telebot

BOT_TOKEN = "8991339663:AAEo80SxpYcDOE4xDzEgxIdB5NqcVkwY5Bk"
bot = telebot.TeleBot(BOT_TOKEN)

def get_crypto_price(coin_id="bitcoin", currency="usd"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies={currency}"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        #Структура ответа: {'bitcoin': {'usd': 65432.1}}
        price = data[coin_id][currency]
        return price
    
    except Exception as e:
        print(f"Ошибка при получении данных: {e}")
        return None
    
# Запуск проверки
if __name__ == "__main__":
    print(" Проверяем связь с API...")
    price = get_crypto_price("bitcoin", "usd")

    if price:
        print(f"Текущая цена биткоина: ${price}")
    else:
        print("Не удалось получить цену биткоина.")

def init_db():
    conn = sqlite3.connect('alert.db')
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS subscriptions (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id TEXT,
                   coin TEXT,
                   target_price REAL
                   )
                   ''')
    conn.commit()
    conn.close()

def add_subscription(user_id, coin, target_price):
    conn = sqlite3.connect('alert.db')
    cursor = conn.cursor()
    cursor.execute('''
                   INSERT INTO subscriptions (user_id, coin, target_price)
                   VALUES (?, ?, ?)
                   ''', (user_id, coin, target_price))
    conn.commit()
    conn.close()

def check_alerts():
    """Главная логика: проверяет цены и сверяет с базой"""
    print("\nПроверка цен...")

    #1. Получаем текущую цену BTC
    current_price = get_crypto_price("bitcoin", "usd")
    if not current_price:
        print(" Не удалось получить цену, выходим.")
        return
    print(f" Текущая цена BTC: ${current_price}")

    #2. Получаем все подписки из базы
    conn = sqlite3.connect('alert.db')
    cursor = conn.cursor()
    cursor.execute('SELECT user_id, coin, target_price FROM subscriptions')
    subs = cursor.fetchall()
    conn.close()

    #3. Сверяем
    for sub in subs:
        user, coin, target = sub
        print(f"👤 Проверяем пользователя {user}: цель {target}")

        if current_price >= target:
            print(f"🔔 Внимание {user}! Цена {coin} достигла ${current_price}, что выше вашей цели ${target}!")
        else:
            print(f"❌ {user}, цена {coin} ${current_price} ниже вашей цели ${target}.")

# Запуск
if __name__ == "__main__":
    init_db()

    # Добавляем тестовую подписку (каждый раз при запуске будет добавляться новая, для демонстрации)
    # Допустим, мы хотим алерт, когда BTC пробьёт 76300 (ставим чуть ниже текущей, чтобы сработало сразу)
    add_subscription("user123", "bitcoin", 76300)

    check_alerts()

# 1. Обработчик команды /start /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я Крипто-ботю \n"
                        '/price - узнать цену BTC\n'
                        '/set <цена> - установить алерт\n'
                        "Пример: /set 75000")
# 2. Обработчик команды /price
@bot.message_handler(commands=['price'])
def send_price(message):
    price = get_crypto_price("bitcoin", "usd")
    if price:
        bot.reply_to(message, f"💰 Текущая цена BTC: ${price}")
    else:
        bot.reply_to(message, " Ошибка получения цены.")
# 3. Обработчик команды /set <число>
@bot.message_handler(commands=['set'])
def set_alert(message):
    try:
        # message.text = "/set 75000"
        # Берем часть после пробела
        target_price = float(message.text.split()[1])

        user_id = message.from_user.id
        add_subscription(user_id, "bitcoin", target_price)

        bot.reply_to(message, f"✅ Алерт установлен на ${target_price} для BTC.")
    except (IndexError, ValueError):
        bot.reply_to(message, "❌ Неверный формат. Используйте: /set <цена> (Например: /set 75000)")

# Запуск бота
if __name__ == "__main__":
    init_db()
    print("🤖 Бот запущен...")
    bot.infinity_polling() # Бот будет работать бесконечно