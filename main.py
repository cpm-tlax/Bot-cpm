import telebot

bot = telebot.TeleBot("TU_TOKEN_AQUI")

@bot.message_handler(commands=['start'])
def saludo(message):
    bot.reply_to(message, "Hola! Soy tu bot, ya estoy funcionando")

bot.polling()
