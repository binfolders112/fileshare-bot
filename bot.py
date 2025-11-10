import telebot
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID"))

bot = telebot.TeleBot(BOT_TOKEN)
file_storage = {}

@bot.message_handler(content_types=['photo', 'video'])
def handle_media(message):
    if message.from_user.id != OWNER_ID:
        return  # Hanya pemilik bot bisa kirim media

    if message.photo:
        file_id = message.photo[-1].file_id
        kode = f"photo{len(file_storage)+1}"
        file_storage[kode] = file_id
        bot.reply_to(message, f"Link t.me: https://t.me/{bot.get_me().username}?start={kode}")
    elif message.video:
        file_id = message.video.file_id
        kode = f"video{len(file_storage)+1}"
        file_storage[kode] = file_id
        bot.reply_to(message, f"Link t.me: https://t.me/{bot.get_me().username}?start={kode}")

@bot.message_handler(commands=['start'])
def start(message):
    parts = message.text.split()
    if len(parts) > 1:
        kode = parts[1]
        if kode in file_storage:
            file_id = file_storage[kode]
            if kode.startswith("video"):
                bot.send_video(message.chat.id, file_id)
            else:
                bot.send_photo(message.chat.id, file_id)
        else:
            bot.reply_to(message, "Media tidak ditemukan.")
    else:
        bot.reply_to(message, "Halo! Kirim link t.me dengan kode untuk melihat media.")

bot.infinity_polling()
