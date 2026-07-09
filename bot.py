import telebot
from telebot import types
import time

TOKEN = "8790603735:AAH54pqmrT5DDu6oObG1VGe_nDCp66SJjY8"
CHANNEL = "@ts1514"
OWNER_ID = 6304749756

bot = telebot.TeleBot(TOKEN)
bot.delete_webhook()

print("Bot Started!")

users = {}

def check_join(user_id):
    try:
        time.sleep(3)  # wait for Telegram to update
        member = bot.get_chat_member(CHANNEL, user_id)
        status = member.status
        print(f"Debug: User {user_id} status = {status}")  # logs mein dekh sakte ho
        return status in ['member', 'administrator', 'creator', 'restricted']
    except:
        return False

@bot.message_handler(commands=['start'])
def start(msg):
    if check_join(msg.from_user.id):
        ask_name(msg.chat.id, msg.from_user.id)
    else:
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(types.InlineKeyboardButton("🔗 Join Channel", url="https://t.me/ts1514"))
        markup.add(types.InlineKeyboardButton("✅ Check Join", callback_data="check_join"))
        
        bot.send_message(msg.chat.id,
            "❗ **Pehle Channel Join Karna Zaruri Hai**\n\n"
            "1. @ts1514 channel join karo\n"
            "2. Wapas aake 'Check Join' dabao",
            parse_mode='Markdown',
            reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check_join")
def check_callback(call):
    if check_join(call.from_user.id):
        bot.answer_callback_query(call.id, "✅ Join Confirmed! Registration shuru...")
        ask_name(call.message.chat.id, call.from_user.id)
    else:
        bot.answer_callback_query(call.id, "❌ Abhi bhi join nahi dikha raha.\nChannel join karke 10 seconds wait karo aur phir try karo.", show_alert=True)

def ask_name(chat_id, user_id):
    users[user_id] = {'step': 'name'}
    bot.send_message(chat_id, "📝 Apna **Full Name** bhejo:")

# Rest of the code (data collection + confirmation)
@bot.message_handler(func=lambda m: True)
def collect_info(m):
    uid = m.from_user.id
    if uid not in users:
        return bot.send_message(m.chat.id, "Pehle /start karo.")

    data = users[uid]
    step = data.get('step')

    if step == 'name':
        data['name'] = m.text
        data['step'] = 'gmail'
        bot.send_message(m.chat.id, "📧 Ab **Gmail** bhejo:")

    elif step == 'gmail':
        data['gmail'] = m.text
        data['step'] = 'uid'
        bot.send_message(m.chat.id, "🆔 Ab **UID** bhejo:")

    elif step == 'uid':
        data['uid'] = m.text
        data['step'] = 'gameid'
        bot.send_message(m.chat.id, "🎮 Ab **Game ID** bhejo:")

    elif step == 'gameid':
        data['gameid'] = m.text
        show_confirmation(m.chat.id, uid)

def show_confirmation(chat_id, uid):
    data = users[uid]
    text = f"""**Confirm karo:**

Name: {data['name']}
Gmail: {data['gmail']}
UID: {data['uid']}
Game ID: {data['gameid']}

Sahi hai?"""

    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("✅ Yes", callback_data=f"yes_{uid}"))
    markup.add(types.InlineKeyboardButton("❌ No", callback_data=f"no_{uid}"))
    bot.send_message(chat_id, text, parse_mode='Markdown', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith(("yes_","no_")))
def handle_confirm(call):
    action, uid = call.data.split("_")
    uid = int(uid)
    if action == "yes" and uid in users:
        data = users[uid]
        username = call.from_user.username or "No Username"
        summary = f"""New Participant!\n\nName: {data['name']}\nGmail: {data['gmail']}\nUID: {data['uid']}\nGame ID: {data['gameid']}\nUsername: @{username}\nID: {uid}"""
        bot.send_message(OWNER_ID, summary)
        bot.send_message(call.message.chat.id, "🎉 Registration Successful!")
        del users[uid]
    else:
        bot.send_message(call.message.chat.id, "Cancelled. /start se dubara shuru karo.")
        users.pop(uid, None)

bot.infinity_polling()
