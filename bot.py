from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Token របស់អ្នក
TOKEN = "8126852872:AAEHb0UvaGT65q1uEvoP0oeQR5JqLpUSOuY"

# រក្សាភាសារបស់អ្នកប្រើ
user_language = {}

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["English", "ខ្មែរ"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    await update.message.reply_text("សូមជ្រើសភាសារបស់អ្នក | Please choose your language:", reply_markup=reply_markup)

# ជ្រើសភាសា
async def language_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = update.message.text
    user_id = update.message.from_user.id

    if lang not in ["English", "ខ្មែរ"]:
        await update.message.reply_text("សូមជ្រើសភាសាត្រឹមត្រូវ | Please choose a valid language.")
        return

    user_language[user_id] = lang
    if lang == "English":
        await update.message.reply_text("Language set to English. Send me a YouTube link to download the video.")
    else:
        await update.message.reply_text("ភាសាត្រូវបានកំណត់ទៅខ្មែរ។ សូមផ្ញើ link YouTube ដើម្បីទាញយកវីដេអូ។")

# Main function
if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, language_choice))
    print("Bot is running...")
    app.run_polling()
