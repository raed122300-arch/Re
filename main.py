import os
from telebot import TeleBot

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🔥 البوت اشتغل بنجاح!")

@bot.message_handler(func=lambda msg: True)
def echo(message):
    bot.send_message(message.chat.id, message.text)

bot.infinity_polling()
