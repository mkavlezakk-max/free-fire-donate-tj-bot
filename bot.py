import os
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")

def menu():
    keyboard = [
        [InlineKeyboardButton("💎 Алмосҳо", callback_data="diamonds")],
        [InlineKeyboardButton("🎟 Ваучерҳо", callback_data="voucher")],
        [InlineKeyboardButton("📦 Фармоишҳои ман", callback_data="orders")],
        [InlineKeyboardButton("👨‍💻 Дастгирӣ", callback_data="support")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 Хуш омадед ба FREE FIRE DONATE TJ 🇹🇯\n\n"
        "Хизматрасонии лозимаро интихоб кунед:",
        reply_markup=menu()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "diamonds": "💎 Шумо бахши алмосҳоро интихоб кардед.",
        "voucher": "🎟 Шумо бахши ваучерҳоро интихоб кардед.",
        "orders": "📦 Шумо ҳоло фармоиш надоред.",
        "support": "👨‍💻 Барои дастгирӣ ба админ муроҷиат кунед."
    }

    await query.message.reply_text(messages.get(query.data, "Интихоб қабул шуд."))

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN илова нашудааст!")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
