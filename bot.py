import telebot
from telebot import types

TOKEN = "8790603735:AAH54pqmrT5DDu6oObG1VGe_nDCp66SJjY8"
CHANNEL = "@ts1514"
OWNER_ID = 6304749756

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
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(types.InlineKeyboardButton("Join Channel", url="https://t.me/ts1514"))
        markup.add(types.InlineKeyboardButton("Check Join", callback_data="check"))
        bot.send_message(msg.chat.id, "Welcome! Pehle channel join kar lo.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):
    if check_join(call.from_user.id):
        bot.answer_callback_query(call.id, "Join Confirmed!")
        ask_name(call.message.chat.id, call.from_user.id)
    else:
        bot.answer_callback_query(call.id, "Abhi join nahi kiya!", show_alert=True)

def ask_name(chat_id, user_id):
    users[user_id] = {'step': 'name'}
    bot.send_message(chat_id, "Apna Full Name bhejo")

@bot.message_handler(func=lambda m: True)
def collect(m):
    uid = m.from_user.id
    if uid not in users:
        return bot.send_message(m.chat.id, "Pehle /start karo")

    data = users[uid]
    step = data.get('step')

    if step == 'name':
        data['name'] = m.text
        data['step'] = 'gmail'
        bot.send_message(m.chat.id, "Ab Gmail bhejo")

    elif step == 'gmail':
        data['gmail'] = m.text
        data['step'] = 'uid'
        bot.send_message(m.chat.id, "Ab UID bhejo")

    elif step == 'uid':
        data['uid'] = m.text
        data['step'] = 'gameid'
        bot.send_message(m.chat.id, "Ab Game ID bhejo")

    elif step == 'gameid':
        data['gameid'] = m.text
        
        # Confirmation
        text = f"""Details confirm karo:

Name: {data['name']}
Gmail: {data['gmail']}
UID: {data['uid']}
Game ID: {data['gameid']}

Sahi hai?"""
        
        markup = types.InlineKeyboardMarkup(row_width=2)
        markup.add(types.InlineKeyboardButton("✅ Yes", callback_data=f"yes_{uid}"))
        markup.add(types.InlineKeyboardButton("❌ No", callback_data=f"no_{uid}"))
        
        bot.send_message(m.chat.id, text, reply_markup=markup)

@bot.callback_query_handler(func=lambda call: "_" in call.data)
def confirm(call):
    action, uid = call.data.split("_")
    uid = int(uid)
    
    if action == "yes":
        data = users[uid]
        username = call.from_user.username or "No Username"
        
        final = f"""New Entry!

Name: {data['name']}
Gmail: {data['gmail']}
UID: {data['uid']}
Game ID: {data['gameid']}
User: @{username} ({uid})"""
        
        bot.send_message(OWNER_ID, final)
        bot.send_message(call.message.chat.id, "Registration Complete! Thank you")
        del users[uid]
        
    else:
        bot.send_message(call.message.chat.id, "Cancel ho gaya. Dubara /start karo")
        if uid in users:
            del users[uid]

bot.infinity_polling()
