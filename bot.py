
import telebot

TOKEN = "8828734019:AAFnjys2Wgs6kLVal_V1t6dDzfpEhInhmgM"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['text'])
def echo(message):
    bot.send_message(message.chat.id, "Я получил: " + message.text)

bot.infinity_polling()

