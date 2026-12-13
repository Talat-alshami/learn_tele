import os
from dotenv import load_dotenv

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


def main_menu():
    keyboard = [
        [
            InlineKeyboardButton("👤 حسابي", callback_data="account"),
            InlineKeyboardButton("💰 الرصيد التجريبي", callback_data="balance")
        ],
        [
            InlineKeyboardButton("📥 طلب إيداع تجريبي", callback_data="deposit"),
            InlineKeyboardButton("📤 طلب سحب تجريبي", callback_data="withdraw")
        ],
        [
            InlineKeyboardButton("🎧 الدعم الفني", callback_data="support")
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً بك في البوت التجريبي!\n"
        "اختر الخدمة المطلوبة من القائمة:",
        reply_markup=main_menu()
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    messages = {
        "account": "👤 حسابك التجريبي مسجل في البوت.",
        "balance": "💰 رصيدك الافتراضي: 1000 وحدة تجريبية.",
        "deposit": "📥 هذه محاكاة لطلب إيداع، لا ترسل أموالاً حقيقية.",
        "withdraw": "📤 هذه محاكاة لطلب سحب، لا توجد تحويلات مالية.",
        "support": "🎧 الدعم الفني التجريبي."
    }

    message = messages.get(query.data, "خيار غير معروف.")

    await query.message.reply_text(
        message,
        reply_markup=main_menu()
    )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN غير موجود في ملف .env")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("البوت يعمل...")
    app.run_polling()


if __name__ == "__main__":
    main()