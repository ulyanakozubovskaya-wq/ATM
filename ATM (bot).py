# Сделать телеграм бота-банкомат
#
# 1. При инициадизации нужно затребовать пинкод
# 2. Что можно сделать:
# 	# 1. Проверить баланс
#   # 2. Снять деньги
#   # 3. Пополнить счет
#   # 4. История операций
#
# Нужно использовать reply клавиатуру
from pickle import GLOBAL

import telebot
import time
print(time.ctime())

TOKEN = ""
bot = telebot.TeleBot(TOKEN)

balance = 100
history = []
OPERATION = ("Проверить баланс", "Снять наличные", "Пополнить баланс", "История операций")
PIN = "125"
POK = False


kb = telebot.types.ReplyKeyboardMarkup(True)
kb.add(*OPERATION)

@bot.message_handler(commands=['start']) # /start
def start(message):
    global POK
    POK = False
    bot.send_message(message.chat.id, "Введите PIN:", reply_markup=telebot.types.ReplyKeyboardRemove())

@bot.message_handler(func=lambda message: message.text == "Проверить баланс")
def check_balance(message):
    global POK
    if POK:
        history.append(("Просмотр баланса", time.ctime()))
        bot.send_message(message.chat.id, f"Ваш баланс {balance}")
    else:
        start(message)

@bot.message_handler(func=lambda message: message.text == "Снять наличные")
def cash_withdrawal(message):
    bot.send_message(message.chat.id, "Введите сумму")
    bot.register_next_step_handler(message, minus)
def minus(message):
    summ = int(message.text)
    global balance
    if balance >= summ:
        balance -= summ
        bot.send_message(message.chat.id, f"Вы сняли  {summ}")
        bot.send_message(message.chat.id,f"Остаток баланса  {balance}")
        history.append(f"Снятие наличных: - {summ} -  {time.ctime()}")
    else:
        bot.send_message(message.chat.id, f"Недостаточно средаств")

@bot.message_handler(func=lambda message: message.text == "Пополнить баланс")
def deposit_cash(message):
    bot.send_message(message.chat.id, "Введите сумму")
    bot.register_next_step_handler(message, add)
def add(message):
    global balance
    summ = int(message.text)
    balance += summ
    bot.send_message(message.chat.id, f"Вы пополнили баланс на  {summ}")
    bot.send_message(message.chat.id, f"Остаток баланса  {balance}")
    history.append(f"Пополнение баланса: -  {summ}, -  {time.ctime()}")

@bot.message_handler(func=lambda message: message.text == "История операций")
def history_op(message):
    if not history:
        bot.send_message(message.chat.id, "История пуста.")
    else:

        bot.send_message(message.chat.id, f"История:{history}")

@bot.message_handler(func=lambda message: True)
def enter(message):
    global POK
    if not POK:
        if PIN == message.text:
            POK = True
            bot.send_message(message.chat.id, "PIN принят")
            bot.send_message(message.chat.id, "Сделайте свой выбор", reply_markup=kb)
        else:
            bot.send_message(message.chat.id, "Неверный PIN ")


bot.polling()