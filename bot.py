import os
import logging
import httpx
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, ContextTypes, filters
)

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("DCN_API_KEY")
BASE_URL = "https://dcn.tj/api/v1/donat"

async def api_get(path):
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.get(
            BASE_URL + path,
            headers={"X-API-Key": API_KEY, "Accept": "application/json"}
        )
        r.raise_for_status()
        return r.json()

async def api_post(path, data):
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(
            BASE_URL + path,
            headers={
                "X-API-Key": API_KEY,
                "Accept": "application/json",
                "Content-Type": "application/json"
            },
            json=data
        )
        r.raise_for_status()
        return r.json()

def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💎 Diamonds / Пакетҳо", callback_data="diamonds")],
        [InlineKeyboardButton("🎟 Ваучер", callback_data="voucher")],
        [InlineKeyboardButton("📦 Заказҳои ман", callback_data="orders")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 FREE FIRE DONATE TJ\n\nХуш омадед!\nХизматрасониро интихоб кунед:",
        reply_markup=main_menu()
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    if q.data in ("diamonds", "voucher"):
        context.user_data["category"] = q.data
        try:
            data = await api_get("/games/free-fire")
            context.user_data["catalog"] = data
            await q.message.reply_text(
                "Каталог аз API гирифта шуд. "
                "Ҳоло сохтори каталогро бояд мувофиқ созем."
            )
        except Exception as e:
            logging.exception(e)
            await q.message.reply_text(
                "Каталог гирифта нашуд. API ё маълумоти каталогро бояд санҷем."
            )

    elif q.data == "orders":
        await q.message.reply_text(
            "Барои санҷидани заказҳо, версияи навбатии ботро пайваст мекунем."
        )

async def player_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("awaiting_id"):
        return

    context.user_data["player_id"] = update.message.text.strip()
    context.user_data["awaiting_id"] = False

    await update.message.reply_text(
        "🆔 ID қабул шуд:\n"
        + context.user_data["player_id"]
        + "\n\nКаталогро баъд аз санҷиши API пайваст мекунем."
    )

def main():
    if not BOT_TOKEN or not API_KEY:
        raise RuntimeError("BOT_TOKEN ё DCN_API_KEY танзим нашудааст.")

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, player_id))
    app.run_polling()

if __name__ == "__main__":
    main()
