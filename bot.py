import telebot
from telebot import types

TOKEN = "8790603735:AAH54pqmrT5DDu6oObG1VGe_nDCp66SJjY8"
CHANNEL = "@ts1514"           # Force join channel
DATA_CHANNEL = "https://t.me/+a9TP2wKYrYMzZDll"   # ← Yahan apna channel/group ka username daal do

bot = telebot.TeleBot(TOKEN)
bot.delete_webhook()

print("Bot Started!")

users = {}

@bot.message_handler(commands=['start'])
def start(msg):
    bot.send_message(msg.chat.id, "📝 Send your Full Name:")
    users[msg.from_user.id] = {'step': 'name'}

@bot.message_handler(func=lambda m: True)
def collect(m):
    uid = m.from_user.id
    if uid not in users:
        return bot.send_message(m.chat.id, "Use /start to register.")

    data = users[uid]
    step = data.get('step')

    if step == 'name':
        data['name'] = m.text
        data['step'] = 'gmail'
        bot.send_message(m.chat.id, "📧 Send your Gmail:")

    elif step == 'gmail':
        data['gmail'] = m.text
        data['step'] = 'uid'
        bot.send_message(m.chat.id, "🆔 Send your UID:")

    elif step == 'uid':
        data['uid'] = m.text
        data['step'] = 'gameid'
        bot.send_message(m.chat.id, "🎮 Send your Game ID:")

    elif step == 'gameid':
        data['gameid'] = m.text
        username = m.from_user.username or "No Username"
        
        summary = f"""🔔 New Contest Registration

**Name:** {data['name']}
**Gmail:** {data['gmail']}
**UID:** {data['uid']}
**Game ID:** {data['gameid']}
**Username:** @{username}
**User ID:** {uid}
**Time:** {m.date}"""

        # Data Channel/Group mein bhejega
        try:
            bot.send_message(DATA_CHANNEL, summary, parse_mode='Markdown')
            bot.send_message(m.chat.id, "🎉 Registration Successful! Your details have been submitted.")
        except:
            bot.send_message(m.chat.id, "Registration done but failed to send to channel. Contact admin.")
        
        del users[uid]

bot.infinity_polling()
