import telebot

# ضع التوكن بتاعك هنا من @BotFather
bot = telebot.TeleBot("PUT_YOUR_TOKEN_HERE")

FILE = "total.txt"

try:
    total = int(open(FILE).read())
except:
    total = 0

def save():
    open(FILE, "w").write(str(total))

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "أهلاً! ابعتلي رقم وأنا أجمعه لك. اكتب الإجمالي عشان تشوف المجموع، أو جديد عشان نبدأ من الأول.")

@bot.message_handler(func=lambda m: m.text == "الإجمالي")
def show_total(message):
    bot.reply_to(message, f"الإجمالي: {total}")

@bot.message_handler(func=lambda m: m.text == "جديد")
def reset(message):
    global total
    total = 0
    save()
    bot.reply_to(message, "بدأنا من جديد")

@bot.message_handler(func=lambda m: True)
def add_expense(message):
    global total
    try:
        total = total + int(message.text)
        save()
        bot.reply_to(message, f"اتضاف. الإجمالي: {total}")
    except:
        bot.reply_to(message, "ابعت رقم، أو اكتب الإجمالي")

bot.infinity_polling()
