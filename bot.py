import telebot
import time
from datetime import datetime

# توکن جدید و سالم رو از BotFather بگیر و اینجا بذار
TOKEN = '8604260086:AAFxWw9twhq6Itwu3tQzq2cLisC38fVTytE'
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

WELCOME_TEXT = (
    "سلام! به ربات بانک تست بیگ‌بنگ خوش آمدید. 🌟\n\n"
    "لطفاً بخش مورد نظر خود را انتخاب کنید:"
)

# 📘 قیمت‌های دوره جامع (نقدی)
comprehensive_prices = {
    "comp_zist": ("بانک تست زیست جامع", "499,000"),
    "comp_shimi": ("بانک تست شیمی جامع", "449,000"),
    "comp_fizik": ("بانک تست فیزیک جامع", "419,000"),
    "comp_math": ("بانک تست ریاضی جامع", "449,000"),
    "comp_full": ("پکیج کامل هر ۴ بانک تست (جامع)", "1,500,000")
}

# 📗 قیمت‌های پایه دهم
grade10_prices = {
    "g10_zist": ("بانک تست زیست دهم", "180,000"),
    "g10_shimi": ("بانک تست شیمی دهم", "160,000"),
    "g10_fizik": ("بانک تست فیزیک دهم", "160,000"),
    "g10_full": ("پکیج کامل پایه دهم (هر ۳ درس - تخفیف ویژه)", "400,000")
}

all_products = {**comprehensive_prices, **grade10_prices}
user_selected_product = {}

def get_main_menu_markup():
    markup = telebot.types.InlineKeyboardMarkup()
    markup.row(
        telebot.types.InlineKeyboardButton("📚 دوره جامع", callback_data="menu_comprehensive"),
        telebot.types.InlineKeyboardButton("🌱 پایه دهم", callback_data="menu_grade10")
    )
    return markup

def get_comprehensive_markup():
    markup = telebot.types.InlineKeyboardMarkup()
    markup.row(telebot.types.InlineKeyboardButton("🧬 زیست جامع - 499,000 تومان", callback_data="comp_zist"))
    markup.row(telebot.types.InlineKeyboardButton("🧪 شیمی جامع - 449,000 تومان", callback_data="comp_shimi"))
    markup.row(telebot.types.InlineKeyboardButton("⚗️ فیزیک جامع - 419,000 تومان", callback_data="comp_fizik"))
    markup.row(telebot.types.InlineKeyboardButton("📐 ریاضی جامع - 449,000 تومان", callback_data="comp_math"))
    markup.row(telebot.types.InlineKeyboardButton("🔥 پکیج کامل ۴ درس - 1,500,000 تومان", callback_data="comp_full"))
    markup.row(telebot.types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
    return markup

def get_grade10_markup():
    markup = telebot.types.InlineKeyboardMarkup()
    markup.row(telebot.types.InlineKeyboardButton("🧬 زیست دهم - 180,000 تومان", callback_data="g10_zist"))
    markup.row(telebot.types.InlineKeyboardButton("🧪 شیمی دهم - 160,000 تومان", callback_data="g10_shimi"))
    markup.row(telebot.types.InlineKeyboardButton("⚗️ فیزیک دهم - 160,000 تومان", callback_data="g10_fizik"))
    markup.row(telebot.types.InlineKeyboardButton("🔥 پکیج کامل ۳ درس - 400,000 تومان (تخفیف ویژه)", callback_data="g10_full"))
    markup.row(telebot.types.InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back_to_main"))
    return markup

def get_persistent_keyboard():
    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(telebot.types.KeyboardButton("🏠 منوی اصلی / شروع"))
    keyboard.add(
        telebot.types.KeyboardButton("🎁 زیست پارسال (رایگان)"),
        telebot.types.KeyboardButton("🎁 شیمی پارسال (رایگان)")
    )
    keyboard.add(
        telebot.types.KeyboardButton("📞 ارتباط با پشتیبانی"),
        telebot.types.KeyboardButton("📖 توضیحات بانک تست‌ها")
    )
    return keyboard

@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        bot.send_message(
            message.chat.id,
            WELCOME_TEXT,
            reply_markup=get_main_menu_markup()
        )
        bot.send_message(
            message.chat.id,
            "دسترسی سریع به منوها و آرشیوهای رایگان از طریق دکمه‌های پایین صفحه:",
            reply_markup=get_persistent_keyboard()
        )
    except Exception as e:
        print(f"Start command error: {e}")

@bot.message_handler(content_types=['text'], func=lambda message: message.text in [
    "🏠 منوی اصلی / شروع",
    "📞 ارتباط با پشتیبانی",
    "📖 توضیحات بانک تست‌ها",
    "🎁 زیست پارسال (رایگان)",
    "🎁 شیمی پارسال (رایگان)"
])
def handle_persistent_buttons(message):
    try:
        if message.text == "🏠 منوی اصلی / شروع":
            bot.send_message(
                message.chat.id,
                WELCOME_TEXT,
                reply_markup=get_main_menu_markup()
            )
        elif message.text == "🎁 زیست پارسال (رایگان)":
            free_zist_markup = telebot.types.InlineKeyboardMarkup()
            free_zist_markup.add(telebot.types.InlineKeyboardButton("🚀 ورود به کانال زیست پارسال", url=FREE_ZIST_LINK))
            bot.send_message(
                message.chat.id,
                "این هم هدیه شما؛ برای دریافت بانک تست زیست پارسال به صورت کاملاً رایگان، روی دکمه زیر بزنید:",
                reply_markup=free_zist_markup
            )
        elif message.text == "🎁 شیمی پارسال (رایگان)":
            free_shimi_markup = telebot.types.InlineKeyboardMarkup()
            free_shimi_markup.add(telebot.types.InlineKeyboardButton("🚀 ورود به کانال شیمی پارسال", url=FREE_SHIMI_LINK))
            bot.send_message(
                message.chat.id,
                "این هم هدیه شما؛ برای دریافت بانک تست شیمی پارسال به صورت کاملاً رایگان، روی دکمه زیر بزنید:",
                reply_markup=free_shimi_markup
            )
        elif message.text == "📞 ارتباط با پشتیبانی":
            user_markup = telebot.types.InlineKeyboardMarkup()
            user_markup.add(telebot.types.InlineKeyboardButton("💬 چت با پشتیبانی", url=f"https://t.me/{SUPPORT_USERNAME}"))
            bot.send_message(
                message.chat.id,
                "برای ارتباط مستقیم با پشتیبانی و پرسیدن سوالات خود، روی دکمه زیر بزنید:",
                reply_markup=user_markup
            )
        elif message.text == "📖 توضیحات بانک تست‌ها":
            description_text = (
                "🔥 پرواز به سمت درصد ۱۰۰ با بانک تست‌های خفنِ «بیگ‌‌بنگ»! 🔥\n\n"
                "رفیق، اگر دنبال اینی که تو کنکور بترکونی و دیگه توی درس‌های اختصاصی لنگ هیچ منبعی نباشی، درست اومدی! ما اینجا گلِ سرسبدِ سوالات آزمون‌های معتبر کشور رو برات یکجا جمع کردیم تا هیچ نکته‌ای از دستت در نره. 🎯\n\n"
                "📌 تو این پکیج چی داریم؟\n\n"
                "🧬 زیست‌شناسی:\n"
                "- ماز (سالیانه و پرمیوم)\n"
                "- زیستاز (سالیانه و پیشرفته)\n"
                "- خیلی سبز (سالیانه و پلاس)\n"
                "- آرمان\n\n"
                "🧪 شیمی:\n"
                "- قلم‌چی\n"
                "- ماز\n"
                "- ماراتون\n"
                "- خیلی سبز\n\n"
                "⚗️ فیزیک:\n"
                "- قلم‌چی\n"
                "- ماز\n"
                "- ماراتون\n"
                "- خیلی سبز\n"
                "- مدارس برتر\n\n"
                "📐 ریاضی:\n"
                "- قلم‌چی\n"
                "- ماراتون\n"
                "- خیلی سبز\n"
                "- ماز\n"
                "- مدارس برتر\n"
                "- آلفا\n\n"
                "🚀 چرا بانک تست بیگ‌بنگ بی‌رقیبه؟\n\n"
                "💯 پوشش صددرصدی: تمام مباحث، فعالیت‌ها و ریزبه‌ریزِ تمرین‌های کتاب درسی رو شخم زدیم؛ هیچ چیزی از قلم نیفتفته!\n\n"
                "🧠 توسط رتبه‌برترها و طراحان: سوالات توسط رتبه‌های برتر کنکور و طراحان مطرح آزمون‌ها گلچین شدن تا کیفیت کار صددرصد تضمینی باشه.\n\n"
                "📈 همگام با سختی کنکور: سوالات دقیقاً متناسب با سطح دشواری کنکور طراحی شدن تا توی جلسه آزمون هیچ سورپرایزی برات وجود نداشته باشه.\n\n"
                "💪 برای چه سطحی مناسبه؟\n"
                "• پایه متوسط و قوی داری؟ ازت یه غولِ بی‌رقیب می‌سازیم!\n"
                "• پایه ضعیفی داری؟ کاری می‌کنیم خودت با دیدن پیشرفتت شاخ درآری!\n\n"
                "🛡 خیالت راحتِ راحت؛ تضمین ۱۰۰ درصدی!\n"
                "انقدر از کارمون مطمئنیم که تضمین برگشت وجه در صورت نارضایتی گذاشتیم تا با خیالِ تختِ تخت خرید کنی.\n\n"
                "💡 با این بانک تست، پرونده‌ی کتاب‌های کمک‌درسی قطور و گیج‌کننده برای همیشه بسته میشه و کاملاً بی‌نیاز میشی.\n\n"
                "👇 بخش مورد نظر خود رو انتخاب کن:"
            )
            bot.send_message(
                message.chat.id,
                description_text,
                reply_markup=get_main_menu_markup()
            )
    except Exception as e:
        print(f"Persistent button error: {e}")

@bot.message_handler(content_types=['photo', 'document'])
def handle_receipt(message):
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    username = message.from_user.username

    chat_info = f"@{username}" if username else "بدون آیدی"
    product_purchased = user_selected_product.get(user_id, "نامشخص")

    purchase_time = datetime.now()
    date_str = purchase_time.strftime('%Y-%m-%d %H:%M')

    markup = telebot.types.InlineKeyboardMarkup()
    if username:
        markup.add(telebot.types.InlineKeyboardButton("💬 چت مستقیم با کاربر", url=f"https://t.me/{username}"))
    markup.add(telebot.types.InlineKeyboardButton("✅ تایید فیش", callback_data=f"approve_{user_id}"))

    caption = (
        f"🚨 فیش واریزی جدید!\n\n"
        f"📦 محصول: {product_purchased}\n"
        f"👤 نام: {user_name}\n"
        f"🔗 آیدی: {chat_info}\n"
        f"🆔 آیدی عددی: {user_id}\n"
        f"📅 تاریخ ثبت فیش: {date_str}\n\n"
        "برای تایید روی دکمه زیر بزنید."
    )

    if message.photo:
        file_id = message.photo[-1].file_id
        for admin_id in ADMIN_IDS:
            try:
                bot.send_photo(admin_id, file_id, caption=caption, reply_markup=markup)
            except Exception as e:
                print(f"Admin photo error: {e}")
    elif message.document:
        file_id = message.document.file_id
        for admin_id in ADMIN_IDS:
            try:
                bot.send_document(admin_id, file_id, caption=caption, reply_markup=markup)
            except Exception as e:
                print(f"Admin doc error: {e}")

    user_markup = telebot.types.InlineKeyboardMarkup()
    user_markup.add(telebot.types.InlineKeyboardButton("💬 ارتباط با پشتیبانی", url=f"https://t.me/{SUPPORT_USERNAME}"))

    try:
        bot.send_message(
            message.chat.id,
            f"✅ فیش شما برای {product_purchased} دریافت شد. پس از بررسی توسط مدیریت، دسترسی ارسال خواهد شد.",
            reply_markup=user_markup
        )
    except Exception as e:
        print(f"User receipt ack error: {e}")

@bot.callback_query_handler(func=lambda call: call.data in ["menu_comprehensive", "menu_grade10", "back_to_main"])
def handle_menu_selection(call):
    try:
        bot.answer_callback_query(call.id)
    except Exception:
        pass

    if call.data == "menu_comprehensive":
        try:
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text="📚 بخش دوره جامع\n\nمحصول مورد نظر خود را انتخاب کنید:",
                reply_markup=get_comprehensive_markup()
            )
        except Exception as e:
            print(f"Edit comprehensive menu error: {e}")

    elif call.data == "menu_grade10":
        try:
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text="🌱 بخش پایه دهم\n\nمحصول مورد نظر خود را انتخاب کنید:",
                reply_markup=get_grade10_markup()
            )
        except Exception as e:
            print(f"Edit grade10 menu error: {e}")

    elif call.data == "back_to_main":
        try:
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text=WELCOME_TEXT,
                reply_markup=get_main_menu_markup()
            )
        except Exception as e:
            print(f"Back main error: {e}")

@bot.callback_query_handler(func=lambda call: call.data in all_products)
def handle_buy_callback(call):
    try:
        bot.answer_callback_query(call.id)
    except Exception:
        pass

    user_id = call.from_user.id
    item_name, price = all_products[call.data]
    user_selected_product[user_id] = item_name

    text = (
        f"🛒 خرید {item_name}\n\n"
        f"💵 مبلغ قابل پرداخت: {price} تومان\n\n"
        "💳 شماره کارت: 5022291535771289 به نام سیدحمیدرضامحسنی راد\n\n"
        "📷 لطفاً وجه را واریز کرده و عکس فیش را همینجا ارسال کنید."
    )

    try:
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=text
        )
    except Exception as e:
        print(f"Edit buy text error: {e}")

@bot.callback_query_handler(func=lambda call: call.data.startswith("approve_"))
def handle_approve_callback(call):
    try:
        bot.answer_callback_query(call.id)
    except Exception:
        pass

    if call.from_user.id not in ADMIN_IDS:
        try:
            bot.answer_callback_query(call.id, "شما دسترسی ادمین ندارید!", show_alert=True)
        except Exception:
            pass
        return

    user_id = int(call.data.split("_")[1])
    user_markup = telebot.types.InlineKeyboardMarkup()
    user_markup.add(telebot.types.InlineKeyboardButton("💬 ارتباط با پشتیبانی", url=f"https://t.me/{SUPPORT_USERNAME}"))

    try:
        bot.send_message(
            user_id,
            "✅ فیش واریزی شما تایید شد! برای دریافت لینک دسترسی با پشتیبانی در ارتباط باشید:",
            reply_markup=user_markup
        )
    except Exception as e:
        print(f"User send error: {e}")

    try:
        bot.edit_message_caption(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            caption=call.message.caption + "\n\n🟢 وضعیت: تایید شد توسط ادمین"
        )
    except Exception as e:
        print(f"Caption edit error: {e}")

if __name__ == "__main__":
    while True:
        try:
            bot.infinity_polling(timeout=60, long_polling_timeout=30)
        except Exception as e:
            print(f"Polling Error: {e}")
            time.sleep(3)
