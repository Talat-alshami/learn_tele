from telegram import Update
from telegram.ext import (
    ConversationHandler,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from database import get_user, create_user
from keyboards.main import main_menu

WAITING_FOR_NAME = 1


async def start_registration(update, context):
    telegram_id = update.effective_user.id
    user = get_user(telegram_id)

    if user:
        await update.message.reply_text(
            f"مرحباً بعودتك يا {user[1]}!\n"
            "اختر العملية المطلوبة:",
            reply_markup=main_menu()
        )
        return ConversationHandler.END

    await update.message.reply_text(
        "مرحباً بك لأول مرة!\n\n"
        "لإنشاء حساب تجريبي، أرسل اسمك:"
    )

    return WAITING_FOR_NAME


async def receive_name(update, context):
    name = update.message.text.strip()

    if len(name) < 2 or len(name) > 40:
        await update.message.reply_text(
            "يجب أن يكون الاسم بين حرفين و40 حرفاً."
        )
        return WAITING_FOR_NAME

    telegram_id = update.effective_user.id

    if not get_user(telegram_id):
        create_user(telegram_id, name)

    await update.message.reply_text(
        f"تم إنشاء حسابك بنجاح يا {name}!\n"
        "اختر العملية المطلوبة:",
        reply_markup=main_menu()
    )

    return ConversationHandler.END


async def cancel_registration(update, context):
    await update.message.reply_text(
        "تم إلغاء التسجيل. أرسل /start للبدء مجدداً."
    )
    return ConversationHandler.END


def build_registration_handler():
    return ConversationHandler(
        entry_points=[
            CommandHandler("start", start_registration)
        ],
        states={
            WAITING_FOR_NAME: [
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    receive_name
                )
            ]
        },
        fallbacks=[
            CommandHandler("cancel", cancel_registration)
        ],
        allow_reentry=True,
    )