import telebot
import time
import os
from datetime import datetime

# ترجیحاً در Railway متغیر محیطی BOT_TOKEN بساز؛ اگر نبود از مقدار پیش‌فرض استفاده می‌کند
TOKEN = os.getenv("BOT_TOKEN", "YOUR_NEW_BOT_TOKEN_HERE")
bot = telebot.TeleBot(TOKEN)

try:
    bot.remove_webhook(drop_pending_updates=True)
except Exception:
    pass

ADMIN_IDS = [
    6202317657,
    8304730388
]

SUPPORT_USERNAME = "Sup_Bigbang"
FREE_ZIST_LINK = "https://t.me/Bigbangzist"
FREE_SHIMI_LINK = "https://t.me/Bigbangchem"

cash_prices = {
    "cash_zist": ("بانک تست زیست جامع", "499,000"),
    "cash_shimi": ("بانک تست شیمی جامع", "449,000"),
    "cash_fizik": ("بانک تست فیزیک جامع", "419,000"),
    "cash_math": ("بانک تست ریاضی جامع", "449,000"),
    "cash_full": ("پکیج کامل هر ۴ بانک تست", "1,500,000")
}

user_selected_product = {}

def get_main_menu_markup():
    markup = telebot.types.InlineKeyboardMarkup()
    markup.row(telebot.types.InlineKeyboardButton("💳 خرید نقدی بانک تست‌ها", callback_data="mode_cash"))
    return markup

def get_cash_markup():
    markup = telebot.types.InlineKeyboardMarkup()
    markup.row(telebot.types.InlineKeyboardButton("🧬 زیست جامع - 499,000 تومان", callback_data="cash_zist"))
    markup.row(telebot.types.InlineKeyboardButton("🧪 شیمی جامع - 449,000 تومان", callback_data="cash_shimi"))
    markup.row(telebot.types.InlineKeyboardButton("⚗️ فیزیک جامع - 419,000 تومان", callback_data="cash_fizik"))
    markup.row(telebot.types.InlineKeyboardButton("📐 ریاضی جامع - 44
