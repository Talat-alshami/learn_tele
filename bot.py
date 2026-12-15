import os
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
    CommandHandler,
)

from database import initialize_database
from handlers.registration import build_registration_handler
from keyboards.main import main_menu
from handlers.deposit import (deposit_handler ,receive_demo_amount ,receive_demo_reference,receive_demo_photo,receive_demo_wallet,skip_demo_memo,receive_demo_memo,)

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
    app.add_handler(CommandHandler("skip", skip_demo_memo))
    app.add_handler(
    CallbackQueryHandler(
        deposit_handler,
        pattern="^(deposit|bank_al_kuraimi|bank_aden|back_main|currency_USD|currency_SAR|currency_YER_NEW|currency_YER_OLD|crypto_menu|crypto_BTC|crypto_ETH|crypto_USDT|network_TRC20|network_SOL|network_ERC20|network_BEP20|demo_confirm|demo_cancel|restart_demo|contact_admin)$"
    )
    )

    async def demo_text_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE
    ):
        if context.user_data.get("awaiting_demo_memo"):
            await receive_demo_memo(update, context)
        elif context.user_data.get("awaiting_demo_wallet"):
            await receive_demo_wallet(update, context)
        elif context.user_data.get("awaiting_demo_reference"):
            await receive_demo_reference(update, context)
        elif context.user_data.get("awaiting_demo_amount"):
            await receive_demo_amount(update, context)


    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            demo_text_handler
        ),
        group=1
    )
    app.add_handler(
    MessageHandler(
        filters.PHOTO,
        receive_demo_photo
        ),
        group=1
    )

    print("البوت يعمل...")
    app.run_polling()


if __name__ == "__main__":
    main()