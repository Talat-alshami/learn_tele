import os
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters
)

from database import initialize_database
from handlers.registration import build_registration_handler
from keyboards.main import main_menu
from handlers.deposit import deposit_handler ,receive_demo_amount

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


async def menu_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if query.data == "deposit":
        message = (
            "📥 قسم الإيداع التجريبي\n\n"
            "سيتم بناء خطوات المحاكاة في المرحلة التالية."
        )

    elif query.data == "withdraw":
        message = (
            "📤 قسم السحب التجريبي\n\n"
            "سيتم بناء خطوات المحاكاة في المرحلة التالية."
        )

    else:
        message = "خيار غير معروف."

    await query.message.reply_text(
        message,
        reply_markup=main_menu()
    )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN غير موجود في ملف .env")

    initialize_database()

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(build_registration_handler())
    app.add_handler(
    CallbackQueryHandler(
        deposit_handler,
        pattern="^(deposit|bank_al_kuraimi|bank_aden|back_main|currency_USD|currency_SAR|currency_YER_NEW|currency_YER_OLD)$"
    )
    )

    app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        receive_demo_amount
    ),
    group=1
    )

    print("البوت يعمل...")
    app.run_polling()


if __name__ == "__main__":
    main()