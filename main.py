import os
import telebot

bot = telebot.TeleBot(os.environ.get("BOT_TOKEN"))

@bot.message_handler(commands=['start'])
def saludo(message):
    bot.reply_to(message, "Hola! Soy tu bot")

bot.polling()
