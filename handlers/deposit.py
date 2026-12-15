from telegram import Update,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import DEMO_EXCHANGE_RATES,DEMO_CRYPTO_PRICES_USD,DEMO_FEE_PERCENT,DEMO_ACCOUNTS,ADMIN_USERNAME
from keyboards.deposit import (deposit_banks_menu, deposit_currencies_menu , crypto_currencies_menu,crypto_networks_menu)
from keyboards.main import main_menu
from database import get_user  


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
    elif query.data == "crypto_menu":
        await query.message.reply_text(
            "🪙 اختر العملة المشفرة في المحاكاة:",
            reply_markup=crypto_currencies_menu()
        )

    elif query.data.startswith("crypto_"):
        crypto_code = query.data.replace("crypto_", "")

        crypto_names = {
            "BTC": "Bitcoin (BTC)",
            "ETH": "Ethereum (ETH)",
            "USDT": "USDT (USDT)",
        }

        if crypto_code not in crypto_names:
            await query.message.reply_text("عملة غير معروفة.")
            return

        context.user_data["selected_crypto"] = crypto_code

        await query.message.reply_text(
            f"اخترت {crypto_names[crypto_code]}.\n\n"
            "اختر الشبكة في المحاكاة:",
            reply_markup=crypto_networks_menu()
        )
        
    elif query.data.startswith("network_"):
        network_code = query.data.replace("network_", "")

        network_names = {
            "TRC20": "TRC20",
            "SOL": "Solana",
            "ERC20": "Ethereum ERC20",
            "BEP20": "BNB Smart Chain BEP20",
        }

        if network_code not in network_names:
            await query.message.reply_text("شبكة غير معروفة.")
            return

        context.user_data["selected_network"] = network_code
        context.user_data["awaiting_demo_wallet"] = True

        await query.message.reply_text(
            f"تم اختيار الشبكة: {network_names[network_code]}\n\n"
            "أدخل الآن معرّف محفظة تجريبي، مثال:\n"
            "DEMO-WALLET-001\n\n"
            "لا تدخل عنوان محفظتك الحقيقي."
        )
        
    elif query.data == "demo_confirm":
        if not context.user_data.get("awaiting_demo_confirmation"):
            await query.message.reply_text(
                "لا يوجد طلب تجريبي بانتظار التأكيد."
            )
            return

        context.user_data["awaiting_demo_confirmation"] = False

        await query.message.reply_text(
            "✅ تم تسجيل الطلب التجريبي بنجاح.\n"
            "هذه محاكاة تعليمية فقط، ولم يتم تنفيذ أي تحويل."
        )

    elif query.data == "demo_cancel":
        context.user_data["awaiting_demo_confirmation"] = False

        keyboard = [
            [
                InlineKeyboardButton(
                    "🔄 إعادة العملية من البداية",
                    callback_data="restart_demo"
                )
            ],
            [
                InlineKeyboardButton(
                    "👨‍💼 التواصل مع المشرف",
                    callback_data="contact_admin"
                )
            ]
        ]

        await query.message.reply_text(
            "❌ تم إلغاء الطلب التجريبي.\n\n"
            "كيف تريد المتابعة؟\n\n"
            "🔄 إعادة العملية: للبدء من إدخال المبلغ من جديد.\n\n"
            "👨‍💼 التواصل مع المشرف: لطلب المساعدة بخصوص "
            "الطلب التجريبي.\n\n"
            "ملاحظة: هذه محاكاة ولا توجد أموال حقيقية لاسترجاعها.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        ) 
    elif query.data == "restart_demo":
        context.user_data["awaiting_demo_confirmation"] = False

        # حذف بيانات العملية التجريبية السابقة
        keys_to_clear = [
            "demo_amount",
            "selected_crypto",
            "selected_network",
            "demo_wallet",
            "demo_memo",
            "demo_reference",
            "awaiting_demo_wallet",
            "awaiting_demo_memo",
            "awaiting_demo_reference",
            "awaiting_demo_photo",
            "awaiting_demo_amount",
        ]

        for key in keys_to_clear:
            context.user_data.pop(key, None)

        context.user_data["awaiting_demo_amount"] = True

        await query.message.reply_text(
            "🔄 بدأنا عملية تجريبية جديدة.\n\n"
            "أدخل المبلغ الافتراضي من البداية:"
        )
          
    elif query.data == "contact_admin":
        admin_link = f"https://t.me/{ADMIN_USERNAME}"

        keyboard = [
            [
                InlineKeyboardButton(
                    "👨‍💼 التواصل مع المشرف مباشرة",
                    url=admin_link
                )
            ]
        ]

        await query.message.reply_text(
            "👨‍💼 للتواصل مع المشرف، اضغط على الزر أدناه:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        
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

    context.user_data["awaiting_demo_reference"] = True

    await update.message.reply_text(
        f"📋 ملخص المحاكاة\n\n"
        f"البنك: {bank_names.get(bank, bank)}\n"
        f"العملة: {currency_names.get(currency, currency)}\n"
        f"المبلغ الأصلي: {amount:.2f}\n"
        f"القيمة بالدولار: {usd_amount:.2f}\n"
        f"العمولة (5%): -{fee:.2f}\n"
        f"المبلغ الصافي: {net_amount:.2f}\n\n"
        "هذه محاكاة تعليمية فقط.\n\n"
        "أدخل الآن رقماً مرجعياً وهمياً، مثال: DEMO-REF-12345"
    )
    
async def receive_demo_reference(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not context.user_data.get("awaiting_demo_reference"):
        return

    reference = update.message.text.strip()

    if not reference.startswith("DEMO-REF-"):
        await update.message.reply_text(
            "أدخل رقماً مرجعياً تجريبياً يبدأ بـ DEMO-REF-\n"
            "مثال: DEMO-REF-12345"
        )
        return

    context.user_data["demo_reference"] = reference
    context.user_data["awaiting_demo_reference"] = False

    context.user_data["awaiting_demo_photo"] = True

    await update.message.reply_text(
        f"تم حفظ الرقم المرجعي التجريبي: {reference}\n\n"
        "أرسل الآن صورة اختبار عادية غير مرتبطة بأي إيصال أو تحويل مالي."
    )
    
async def receive_demo_photo(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not context.user_data.get("awaiting_demo_photo"):
        return

    context.user_data["awaiting_demo_photo"] = False

    await update.message.reply_text(
        "تم استلام صورة الاختبار بنجاح.\n\n"
        "اختر العملة المشفرة في المحاكاة .",
    reply_markup=crypto_currencies_menu()
    )
    
async def receive_demo_wallet(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not context.user_data.get("awaiting_demo_wallet"):
        return

    wallet = update.message.text.strip()

    if not wallet.startswith("DEMO-WALLET-"):
        await update.message.reply_text(
            "أدخل معرّفاً تجريبياً يبدأ بـ DEMO-WALLET-\n"
            "مثال: DEMO-WALLET-001"
        )
        return

    context.user_data["demo_wallet"] = wallet
    context.user_data["awaiting_demo_wallet"] = False
    context.user_data["awaiting_demo_memo"] = True

    await update.message.reply_text(
        "تم حفظ معرّف المحفظة التجريبي.\n\n"
        "أدخل Memo أو Destination Tag تجريبياً إن وجد، "
        "أو أرسل /skip لتخطي هذه الخطوة."
    )
    
async def skip_demo_memo(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not context.user_data.get("awaiting_demo_memo"):
        await update.message.reply_text(
            "لا توجد خطوة Memo حالية لتخطيها."
        )
        return

    context.user_data["demo_memo"] = None
    context.user_data["awaiting_demo_memo"] = False

    await show_demo_summary(update, context)
    
async def receive_demo_memo(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not context.user_data.get("awaiting_demo_memo"):
        return

    memo = update.message.text.strip()

    if not memo.startswith("DEMO-MEMO-"):
        await update.message.reply_text(
            "أدخل قيمة تجريبية تبدأ بـ DEMO-MEMO-\n"
            "مثال: DEMO-MEMO-123"
        )
        return

    context.user_data["demo_memo"] = memo
    context.user_data["awaiting_demo_memo"] = False

    await show_demo_summary(update, context)
    
async def show_demo_summary(update, context):
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    from config import DEMO_EXCHANGE_RATES, DEMO_CRYPTO_PRICES_USD

    user = get_user(update.effective_user.id)
    name = user[1] if user else "مستخدم تجريبي"

    amount = context.user_data.get("demo_amount")
    currency = context.user_data.get("selected_currency")
    crypto = context.user_data.get("selected_crypto")
    network = context.user_data.get("selected_network")

    if not all([amount, currency, crypto, network]):
        await update.effective_message.reply_text(
            "بيانات المحاكاة غير مكتملة."
        )
        return

    usd_amount = amount / DEMO_EXCHANGE_RATES[currency]
    fee_usd = usd_amount * (DEMO_FEE_PERCENT / 100)
    net_usd = usd_amount - fee_usd

    crypto_price = DEMO_CRYPTO_PRICES_USD[crypto]
    crypto_amount = net_usd / crypto_price

    message = (
        "📋 ملخص العملية التجريبية\n\n"
        f"👤 اسم العميل: {name}\n"
        f"💰 المبلغ الأصلي: {amount:,.2f} {currency}\n"
        f"💵 ما يعادله بالدولار: ${usd_amount:,.2f}\n"
        f"📉 العمولة (5%): ${fee_usd:,.2f}\n"
        f"💵 الصافي بعد العمولة: ${net_usd:,.2f}\n\n"
        f"🪙 العملة المشفرة: {crypto}\n"
        f"📦 الكمية الافتراضية: {crypto_amount:.8f} {crypto}\n"
        f"🌐 الشبكة التجريبية: {network}\n\n"
        "⚠️ جميع الأسعار والنتائج افتراضية للتدريب فقط."
    )

    keyboard = [
        [
            InlineKeyboardButton(
                "✅ تأكيد الطلب التجريبي",
                callback_data="demo_confirm"
            )
        ],
        [
            InlineKeyboardButton(
                "❌ إلغاء",
                callback_data="demo_cancel"
            )
        ]
    ]

    context.user_data["awaiting_demo_confirmation"] = True

    await update.effective_message.reply_text(
        message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )