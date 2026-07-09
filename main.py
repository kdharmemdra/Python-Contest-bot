import telebot
from telebot import types

TOKEN = "8790603735:AAH54pqmrT5DDu6oObG1VGe_nDCp66SJjY8"
CHANNEL = "@ts1514"
OWNER_ID = 6304749756   # Aapka ID

bot = telebot.TeleBot(TOKEN)
users = {}

def check_join(user_id):
    try:
        status = bot.get_chat_member(CHANNEL, user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

@bot.message_handler(commands=['start'])
def start(msg):
    if check_join(msg.from_user.id):
        ask_name(msg.chat.id, msg.from_user.id)
    else:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("Join Channel", url="https://t.me/ts1514"))
        markup.add(types.InlineKeyboardButton("✅ Check Join", callback_data="check"))
        bot.send_message(msg.chat.id, "🎉 Welcome to TS1514 Contest!\n\nPehle @ts1514 channel join kar lo phir details bharo.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):
    if check_join(call.from_user.id):
        bot.answer_callback_query(call.id, "✅ Join confirmed!")
        ask_name(call.message.chat.id, call.from_user.id)
    else:
        bot.answer_callback_query(call.id, "❌ Abhi join nahi kiya. Pehle join karo!", show_alert=True)

def ask_name(chat_id, user_id):
    users[user_id] = {}
    bot.send_message(chat_id, "📝 Apna **Full Name** bhejo")

@bot.message_handler(func=lambda m: True)
def collect(m):
    uid = m.from_user.id
    if uid not in users:
        return bot.send_message(m.chat.id, "Pehle /start karo")

    d = users[uid]
    if 'name' not in d:
        d['name'] = m.text
        bot.send_message(m.chat.id, "📧 Ab **Gmail** bhejo")
    elif 'gmail' not in d:
        d['gmail'] = m.text
        bot.send_message(m.chat.id, "🆔 Ab **UID** bhejo")
    elif 'uid' not in d:
        d['uid'] = m.text
        bot.send_message(m.chat.id, "🎮 Ab **Game ID** bhejo")
    elif 'gamid' not in d:
        d['gamid'] = m.text
        
        username = m.from_user.username if m.from_user.username else "No Username"
        
        text = f"""✅ **Naya Participant!**

**Name:** {d['name']}
**Gmail:** {d['gmail']}
**UID:** {d['uid']}
**Game ID:** {d['gamid']}
**Telegram Username:** @{username}
**User ID:** {uid}"""

        bot.send_message(OWNER_ID, text)
        bot.send_message(m.chat.id, "🎉 Registration complete! Thank you 🎊")
        
        del users[uid]

bot.infinity_polling()import telebot
from telebot import types

TOKEN = "8790603735:AAH54pqmrT5DDu6oObG1VGe_nDCp66SJjY8"
CHANNEL = "@ts1514"
OWNER_ID = 6304749756   # Aapka ID

bot = telebot.TeleBot(TOKEN)
users = {}

def check_join(user_id):
    try:
        status = bot.get_chat_member(CHANNEL, user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

@bot.message_handler(commands=['start'])
def start(msg):
    if check_join(msg.from_user.id):
        ask_name(msg.chat.id, msg.from_user.id)
    else:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("Join Channel", url="https://t.me/ts1514"))
        markup.add(types.InlineKeyboardButton("✅ Check Join", callback_data="check"))
        bot.send_message(msg.chat.id, "🎉 Welcome to TS1514 Contest!\n\nPehle @ts1514 channel join kar lo phir details bharo.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):
    if check_join(call.from_user.id):
        bot.answer_callback_query(call.id, "✅ Join confirmed!")
        ask_name(call.message.chat.id, call.from_user.id)
    else:
        bot.answer_callback_query(call.id, "❌ Abhi join nahi kiya. Pehle join karo!", show_alert=True)

def ask_name(chat_id, user_id):
    users[user_id] = {}
    bot.send_message(chat_id, "📝 Apna **Full Name** bhejo")

@bot.message_handler(func=lambda m: True)
def collect(m):
    uid = m.from_user.id
    if uid not in users:
        return bot.send_message(m.chat.id, "Pehle /start karo")

    d = users[uid]
    if 'name' not in d:
        d['name'] = m.text
        bot.send_message(m.chat.id, "📧 Ab **Gmail** bhejo")
    elif 'gmail' not in d:
        d['gmail'] = m.text
        bot.send_message(m.chat.id, "🆔 Ab **UID** bhejo")
    elif 'uid' not in d:
        d['uid'] = m.text
        bot.send_message(m.chat.id, "🎮 Ab **Game ID** bhejo")
    elif 'gamid' not in d:
        d['gamid'] = m.text
        
        username = m.from_user.username if m.from_user.username else "No Username"
        
        text = f"""✅ **Naya Participant!**

**Name:** {d['name']}
**Gmail:** {d['gmail']}
**UID:** {d['uid']}
**Game ID:** {d['gamid']}
**Telegram Username:** @{username}
**User ID:** {uid}"""

        bot.send_message(OWNER_ID, text)
        bot.send_message(m.chat.id, "🎉 Registration complete! Thank you 🎊")
        
        del users[uid]

bot.infinity_polling()
