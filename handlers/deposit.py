from telegram import Update
from telegram.ext import ContextTypes
from config import DEMO_EXCHANGE_RATES 
from keyboards.deposit import deposit_banks_menu, deposit_currencies_menu
from keyboards.main import main_menu
from config import DEMO_ACCOUNTS


async def deposit_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if query.data == "deposit":
        await query.message.reply_text(
            "📥 اختر البنك التجريبي:",
            reply_markup=deposit_banks_menu()
        )

    elif query.data == "bank_al_kuraimi":
        context.user_data["selected_bank"] = "al_kuraimi"
        await query.message.reply_text(
            "اخترت بنك الكريمي التجريبي.\nاختر العملة:",
            reply_markup=deposit_currencies_menu()
        )

    elif query.data == "bank_aden":
        context.user_data["selected_bank"] = "aden_bank"
        await query.message.reply_text(
            "اخترت بنك عدن التجريبي.\nاختر العملة:",
            reply_markup=deposit_currencies_menu()
        )

    elif query.data.startswith("currency_"):
        currency_code = query.data.replace("currency_", "")

        currencies = {
            "USD": "الدولار الأمريكي",
            "SAR": "الريال السعودي",
            "YER_NEW": "الريال اليمني الجديد",
            "YER_OLD": "الريال اليمني القديم",
        }

        currency_name = currencies.get(
            currency_code, "عملة غير معروفة"
        )
        context.user_data['selected_currency'] = currency_code
        
        context.user_data['awaiting_demo_amount'] = True

        bank = context.user_data.get(
            "selected_bank", "غير محدد"
        )

        bank_names = {
            "al_kuraimi": "بنك الكريمي التجريبي",
            "aden_bank": "بنك عدن التجريبي",
        }

        bank_code = context.user_data.get("selected_bank")

        account_number = DEMO_ACCOUNTS.get(
            bank_code, {}
        ).get(currency_code, "غير متاح")

        await query.message.reply_text(
            f"🏦 بيانات الحساب التجريبي\n\n"
            f"رقم الحساب: {account_number}\n"
            f"العملة: {currency_name}\n\n"
            "📌 احتفظ برقم الحساب التجريبي.\n\n"
            "والآن أدخل المبلغ الافتراضي الذي تريد اختباره:"
        )
        return 2

    elif query.data == "back_main":
        await query.message.reply_text(
            "القائمة الرئيسية:",
            reply_markup=main_menu()
        )
        
async def receive_demo_amount(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not context.user_data.get("awaiting_demo_amount"):
        return

    try:
        amount = float(update.message.text.strip())

        if not 0 < amount <= 1000000:
            raise ValueError

    except ValueError:
        await update.message.reply_text(
            "أدخل رقماً أكبر من صفر ولا يتجاوز مليوناً."
        )
        return

    context.user_data["awaiting_demo_amount"] = False
    context.user_data["demo_amount"] = amount

    currency = context.user_data.get("selected_currency", "USD")

    rate = DEMO_EXCHANGE_RATES.get(currency)

    if not rate or rate <= 0:
        await update.message.reply_text(
            "العملة غير مدعومة في المحاكاة."
        )
        return

    usd_amount = amount / rate

    fee = usd_amount * 0.05
    net_amount = usd_amount - fee

    bank = context.user_data.get("selected_bank", "")
    currency = context.user_data.get("selected_currency", "")

    bank_names = {
        "al_kuraimi": "بنك الكريمي التجريبي",
        "aden_bank": "بنك عدن التجريبي",
    }

    currency_names = {
        "USD": "الدولار الأمريكي",
        "SAR": "الريال السعودي",
        "YER_NEW": "الريال اليمني الجديد",
        "YER_OLD": "الريال اليمني القديم",
    }

    await update.message.reply_text(
        f"📋 ملخص المحاكاة\n\n"
        f"البنك: {bank_names.get(bank, bank)}\n"
        f"العملة: {currency_names.get(currency, currency)}\n"
        f"المبلغ الأصلي: {amount:.2f}\n"
        f"العمولة (5%): -{fee:.2f}\n"
        f"المبلغ الصافي: {net_amount:.2f}\n\n"
        "هذه محاكاة تعليمية فقط."
    )