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

# استيراد تهيئة قاعدة البيانات
from database import initialize_database

# استيراد معالج تسجيل المستخدم
from handlers.registration import build_registration_handler

# استيراد لوحة القائمة الرئيسية
from keyboards.main import main_menu

# استيراد معالجات الإيداع التجريبي
from handlers.deposit import (
    deposit_handler,
    receive_demo_amount,
    receive_demo_reference,
    receive_demo_photo,
    receive_demo_wallet,
    skip_demo_memo,
    receive_demo_memo,
)

# استيراد معالجات السحب التجريبي
from handlers.withdraw import (
    withdraw_handler,
    receive_withdraw_demo_photo,
    receive_withdraw_demo_amount,
    receive_withdraw_demo_reference,
    receive_withdraw_demo_account,
)

# تحميل متغيرات البيئة من ملف .env
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    from config import ADMIN_ID
    from keyboards.main import admin_main_menu

    # الحصول على رقم حساب المستخدم
    user_id = update.effective_user.id

    # إذا كان المستخدم هو المسؤول
    if user_id == ADMIN_ID:
        await update.message.reply_text(
            "مرحباً بك أيها المسؤول ⚙️\n\n"
            "أهلاً بك في لوحة إدارة البوت.",
            reply_markup=admin_main_menu()
        )

    # إذا كان مستخدماً عادياً
    else:
        await update.message.reply_text(
            "مرحباً بك في البوت التجريبي 👋\n\n"
            "اختر الخدمة التي تريدها:",
            reply_markup=main_menu()
        )

# معالجة أزرار لوحة المستخدم والمسؤول
async def main_keyboard_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    from config import ADMIN_ID

    text = update.message.text
    user_id = update.effective_user.id

    # بدء عملية جديدة
    if text == "🆕 بدء عملية جديدة":
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup

        keyboard = [
            [InlineKeyboardButton("📥 إيداع", callback_data="deposit")],
            [InlineKeyboardButton("📤 سحب", callback_data="withdraw")]
        ]

        await update.message.reply_text(
            "اختر نوع العملية:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # التواصل مع المشرف
    elif text == "💬 التواصل مع المشرف":
        from config import ADMIN_USERNAME

        await update.message.reply_text(
            f"يمكنك التواصل مع المشرف عبر:\nhttps://t.me/{ADMIN_USERNAME}"
        )

    # لوحة تحكم المسؤول
    elif text == "⚙️ لوحة تحكم المسؤول":

        # التحقق من هوية المسؤول
        if user_id != ADMIN_ID:
            await update.message.reply_text(
                "عذراً، ليس لديك صلاحية الوصول إلى هذه اللوحة."
            )
            return

        await update.message.reply_text(
            "⚙️ لوحة تحكم المسؤول\n\n"
            "مرحباً بك. اختر القسم الذي تريد إدارته."
        )



def main():

    # التأكد من وجود رمز البوت في ملف .env
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN غير موجود في ملف .env")

    # إنشاء قاعدة البيانات والجداول المطلوبة
    initialize_database()

    # إنشاء تطبيق Telegram
    app = Application.builder().token(BOT_TOKEN).build()
    
    # استقبال أمر /start وعرض لوحة المستخدم الرئيسية
    app.add_handler(CommandHandler("start", start))

    # استقبال ضغطات أزرار لوحة المستخدم الثابتة
    app.add_handler(
        MessageHandler(
            filters.Regex(
    "^(🆕 بدء عملية جديدة|💬 التواصل مع المشرف|"
    "⚙️ لوحة تحكم المسؤول|💱 إدارة أسعار العملات|"
    "₿ إدارة أسعار العملات المشفرة|➕ إضافة عملة جديدة|"
    "🏦 إدارة البنوك)$"),
            main_keyboard_handler
        ),
        group=0
    )

    # تسجيل معالج تسجيل المستخدم
    app.add_handler(build_registration_handler())

    # تسجيل أمر تخطي Memo في الإيداع التجريبي
    app.add_handler(CommandHandler("skip", skip_demo_memo))

    # تسجيل معالج أزرار الإيداع
    app.add_handler(
        CallbackQueryHandler(
            deposit_handler,
            pattern="^(deposit|bank_al_kuraimi|bank_aden|back_main|currency_USD|currency_SAR|currency_YER_NEW|currency_YER_OLD|crypto_menu|crypto_BTC|crypto_ETH|crypto_USDT|network_TRC20|network_SOL|network_ERC20|network_BEP20|demo_confirm|demo_cancel|restart_demo|contact_admin)$"
        )
    )

    # تسجيل معالج أزرار السحب التجريبي
    app.add_handler(
        CallbackQueryHandler(
            withdraw_handler,
            # استقبال أزرار العملات والشبكات والبنوك والعملات النقدية
pattern="^(withdraw|withdraw_BTC|withdraw_ETH|withdraw_USDT|withdraw_network_TRC20|withdraw_network_ERC20|withdraw_network_BEP20|withdraw_network_SOL|withdraw_bank_al_kuraimi|withdraw_bank_aden_bank|withdraw_fiat_USD|withdraw_fiat_SAR|withdraw_fiat_YER_NEW|withdraw_fiat_YER_OLD)$"
        )
    )

    # معالج الرسائل النصية لخطوات الإيداع والسحب التجريبي
    async def demo_text_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE
    ):

        # أولاً: معالجة كمية العملات الافتراضية في السحب
        if context.user_data.get("awaiting_withdraw_demo_amount"):
            await receive_withdraw_demo_amount(update, context)

        # ثانياً: معالجة الرقم المرجعي الوهمي في السحب
        elif context.user_data.get("awaiting_withdraw_demo_reference"):
            await receive_withdraw_demo_reference(update, context)
            
        # استقبال معرّف الحساب التجريبي في محاكاة السحب
        elif context.user_data.get("awaiting_withdraw_demo_account"):
            await receive_withdraw_demo_account(update, context)

        # ثالثاً: معالجة Memo في الإيداع
        elif context.user_data.get("awaiting_demo_memo"):
            await receive_demo_memo(update, context)

        # رابعاً: معالجة معرّف المحفظة التجريبي في الإيداع
        elif context.user_data.get("awaiting_demo_wallet"):
            await receive_demo_wallet(update, context)

        # خامساً: معالجة الرقم المرجعي التجريبي في الإيداع
        elif context.user_data.get("awaiting_demo_reference"):
            await receive_demo_reference(update, context)

        # سادساً: معالجة المبلغ الافتراضي في الإيداع
        elif context.user_data.get("awaiting_demo_amount"):
            await receive_demo_amount(update, context)

    # استقبال الرسائل النصية الخاصة بالإيداع
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            demo_text_handler
        ),
        group=1
    )

    # استقبال صور الاختبار وتوجيهها للمعالج المناسب
    async def demo_photo_handler(
        update: Update,
        context: ContextTypes.DEFAULT_TYPE
    ):

        # إذا كان البوت ينتظر صورة اختبار للسحب
        if context.user_data.get("awaiting_withdraw_demo_photo"):
            await receive_withdraw_demo_photo(update, context)
            
        # وإلا نمرر الصورة إلى معالج الإيداع التجريبي
        elif context.user_data.get("awaiting_demo_photo"):
            await receive_demo_photo(update, context)

    # تسجيل معالج الصور الموحد لتجنب تعارض معالجي الإيداع والسحب
    app.add_handler(
        MessageHandler(
            filters.PHOTO,
            demo_photo_handler
        ),
        group=1
    )

    # تشغيل البوت
    print("البوت يعمل...")
    app.run_polling()


# نقطة بداية تشغيل البرنامج
if __name__ == "__main__":
    main()