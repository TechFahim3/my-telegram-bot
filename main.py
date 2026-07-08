from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = '8659123652:AAHsNdQP5oRFNwHibwv0b9SdCCxCEK348nw'  # এখানে আপনার BotFather-এর টোকেন দিন
CHANNEL_ID = '@Manual_Pro_Coin_Buyer'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            await update.message.reply_text("স্বাগতম! আপনি আমাদের চ্যানেলের সদস্য।")
        else:
            raise Exception("Not a member")
    except:
        keyboard = [[InlineKeyboardButton("চ্যানেলে জয়েন করুন", url=f"https://t.me/{CHANNEL_ID.replace('@', '')}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("বট ব্যবহার করতে প্রথমে আমাদের চ্যানেলে জয়েন করুন:", reply_markup=reply_markup)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()