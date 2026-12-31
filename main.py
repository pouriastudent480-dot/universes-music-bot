import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@univeress"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)
        if member.status in ["left", "kicked"]:
            keyboard = [[InlineKeyboardButton(
                "عضویت در کانال یونیورس",
                url="https://t.me/univeress"
            )]]
            await update.message.reply_text(
                "برای استفاده از ربات ابتدا عضو کانال شوید.",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
            return
    except Exception:
        await update.message.reply_text("امکان بررسی عضویت نیست.")
        return

    await update.message.reply_text(
        "سلام! 🪐\nآهنگت را بفرست تا برای جداسازی صدای خواننده آماده شود."
    )

async def receive_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "آهنگ دریافت شد. موتور جداسازی صدا هنوز به ربات متصل نشده است."
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.AUDIO | filters.Document.AUDIO, receive_audio))
    app.run_polling()

if __name__ == "__main__":
    main()
  
