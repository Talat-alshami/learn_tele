from telegram import Update
from telegram.ext import ContextTypes

from keyboards.withdraw import (withdraw_crypto_menu,withdraw_networks_menu,
                                withdraw_banks_menu,withdraw_fiat_menu)
from config import NETWORKS,DEMO_WITHDRAW_WALLETS,DEMO_CRYPTO_PRICES_USD,DEMO_EXCHANGE_RATES,BANKS,CURRENCIES,CRYPTO_CURRENCIES

# معالج جميع أزرار وخطوات السحب التجريبي
async def withdraw_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    # الحصول على بيانات الزر الذي ضغط عليه المستخدم
    query = update.callback_query

    # إبلاغ Telegram باستلام ضغطة الزر
    await query.answer()

    # الخطوة الأولى: فتح قائمة السحب التجريبي
    if query.data == "withdraw":

        await query.message.reply_text(
            "📤 قسم السحب التجريبي\n\n"
            "اختر العملة المشفرة:",
            reply_markup=withdraw_crypto_menu()
        )

    # الخطوة الثانية: معالجة اختيار العملة المشفرة
    # نستثني أزرار الشبكات حتى لا تختلط مع أزرار العملات
    # التأكد من أن الزر خاص باختيار عملة مشفرة
    elif (
        query.data.startswith("withdraw_")
        and not query.data.startswith("withdraw_network_")
        and not query.data.startswith("withdraw_bank_")
        and not query.data.startswith("withdraw_fiat_")
    ):

        # استخراج رمز العملة من بيانات الزر
        crypto_code = query.data.replace("withdraw_", "")

        # أسماء العملات المعروضة للمستخدم
        crypto_names = {
            "BTC": "Bitcoin (BTC)",
            "ETH": "Ethereum (ETH)",
            "USDT": "Tether (USDT)",
        }

        # التأكد من أن العملة المختارة مدعومة
        if crypto_code not in crypto_names:
            await query.message.reply_text(
                "العملة غير معروفة."
            )
            return

        # حفظ العملة المختارة في بيانات المستخدم
        context.user_data["withdraw_crypto"] = crypto_code

        # عرض اسم العملة وقائمة الشبكات التجريبية
        await query.message.reply_text(
            f"اخترت {crypto_names[crypto_code]}.\n\n"
            "🌐 اختر شبكة البلوكشين التجريبية:",
            reply_markup=withdraw_networks_menu()
        )

    # الخطوة الثالثة: معالجة اختيار شبكة البلوكشين
    elif query.data.startswith("withdraw_network_"):

        # استخراج رمز الشبكة من بيانات الزر
        network_code = query.data.replace(
            "withdraw_network_", ""
        )

        # البحث عن اسم الشبكة في إعدادات المشروع
        network_name = NETWORKS.get(network_code)

        # التأكد من صحة الشبكة المختارة
        if not network_name:
            await query.message.reply_text(
                "الشبكة غير معروفة."
            )
            return

        # حفظ الشبكة المختارة في بيانات المستخدم
        context.user_data["withdraw_network"] = network_code

        # جلب المعرّف الوهمي الخاص بالشبكة
        demo_wallet = DEMO_WITHDRAW_WALLETS.get(
            network_code,
            "غير متاح"
        )

        # عرض بيانات الشبكة ومعرّف المحاكاة
        await query.message.reply_text(
            f"🌐 الشبكة المختارة: {network_name}\n\n"
            f"🧪 معرّف المحفظة التجريبي:\n"
            f"{demo_wallet}\n\n"
            "⚠️ هذا معرّف وهمي للتدريب فقط، "
            "وليس عنواناً صالحاً لإرسال العملات."
        )

        # الانتقال إلى خطوة صورة الاختبار
        await request_demo_screenshot(update, context)
        
    # معالجة اختيار البنك في محاكاة الاستلام
    elif query.data.startswith("withdraw_bank_"):

        # استخراج رمز البنك من بيانات الزر
        bank_code = query.data.replace(
            "withdraw_bank_", ""
        )

        # أسماء البنوك التجريبية
        bank_names = {
            "al_kuraimi": "بنك الكريمي (تجريبي)",
            "aden_bank": "بنك عدن (تجريبي)",
        }

        # التأكد من صحة البنك المختار
        if bank_code not in bank_names:
            await query.message.reply_text(
                "البنك غير معروف."
            )
            return

        # حفظ البنك المختار في بيانات المحاكاة
        context.user_data["withdraw_bank"] = bank_code

        # عرض البنك المختار وطلب العملة
        await query.message.reply_text(
            f"🏦 البنك المختار: {bank_names[bank_code]}\n\n"
            "💱 اختر العملة النقدية الافتراضية:",
            reply_markup=withdraw_fiat_menu()
        )
        
    # معالجة اختيار العملة النقدية في المحاكاة
    elif query.data.startswith("withdraw_fiat_"):

        # استخراج رمز العملة من بيانات الزر
        fiat_code = query.data.replace(
            "withdraw_fiat_", ""
        )

        # أسماء العملات النقدية التجريبية
        fiat_names = {
            "USD": "الدولار الأمريكي",
            "SAR": "الريال السعودي",
            "YER_NEW": "الريال اليمني الجديد",
            "YER_OLD": "الريال اليمني القديم",
        }

        # التأكد من صحة العملة المختارة
        if fiat_code not in fiat_names:
            await query.message.reply_text(
                "العملة غير معروفة."
            )
            return

        # حفظ العملة المختارة
        context.user_data["withdraw_fiat"] = fiat_code

        # تفعيل انتظار معرّف الحساب الوهمي
        context.user_data["awaiting_withdraw_demo_account"] = True

        # طلب معرّف حساب تجريبي وليس حساباً بنكياً حقيقياً
        await query.message.reply_text(
            f"💱 العملة المختارة: {fiat_names[fiat_code]}\n\n"
            "أدخل معرّف الحساب التجريبي.\n"
            "مثال: DEMO-ACCOUNT-001\n\n"
            "⚠️ لا تدخل رقم حساب بنكي حقيقياً."
        )
        
# طلب صورة اختبار عادية ضمن محاكاة السحب
async def request_demo_screenshot(update, context):

    # تفعيل انتظار صورة الاختبار
    context.user_data["awaiting_withdraw_demo_photo"] = True

    # توضيح نوع الصورة المسموح بها
    await update.effective_message.reply_text(
        "📸 أرسل صورة اختبار عادية لمتابعة المحاكاة.\n\n"
        "⚠️ لا ترسل إيصالات مالية أو بيانات شخصية "
        "أو صوراً تحتوي على معلومات محافظ حقيقية.\n\n"
        "🧪 هذه العملية تدريبية فقط."
    )

# استقبال صورة الاختبار والانتقال إلى إدخال كمية العملات الافتراضية
async def receive_withdraw_demo_photo(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    # التأكد من أن البوت ينتظر صورة اختبار خاصة بالسحب
    if not context.user_data.get("awaiting_withdraw_demo_photo"):
        return

    # إيقاف انتظار الصورة بعد استلامها
    context.user_data["awaiting_withdraw_demo_photo"] = False

    # تفعيل انتظار كمية العملات الافتراضية
    context.user_data["awaiting_withdraw_demo_amount"] = True

    # طلب الكمية من المستخدم ضمن المحاكاة
    await update.message.reply_text(
        "✅ تم استلام صورة الاختبار.\n\n"
        "🧪 أدخل الآن كمية العملات الافتراضية "
        "في المحاكاة.\n\n"
        "مثال: 25.5\n\n"
        "⚠️ لا تدخل كمية إيداع حقيقية."
    )
    
# استقبال كمية العملات الافتراضية في محاكاة السحب
async def receive_withdraw_demo_amount(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    # التأكد من أن البوت ينتظر إدخال الكمية
    if not context.user_data.get("awaiting_withdraw_demo_amount"):
        return

    # قراءة الكمية التي أدخلها المستخدم
    amount_text = update.message.text.strip()

    # التحقق من أن الكمية رقم صالح
    try:
        amount = float(amount_text)

        # رفض الصفر والأرقام السالبة
        if amount <= 0:
            raise ValueError

    except ValueError:
        await update.message.reply_text(
            "⚠️ أدخل كمية افتراضية صحيحة أكبر من صفر."
        )
        return

    # حفظ الكمية في بيانات المستخدم
    context.user_data["withdraw_demo_amount"] = amount

    # إيقاف انتظار الكمية
    context.user_data["awaiting_withdraw_demo_amount"] = False

    # تفعيل انتظار رقم مرجعي وهمي
    context.user_data["awaiting_withdraw_demo_reference"] = True

    # طلب رقم مرجعي تجريبي
    await update.message.reply_text(
        "✅ تم تسجيل الكمية الافتراضية.\n\n"
        "🧪 أدخل الآن رقم المرجع التجريبي.\n\n"
        "مثال: DEMO-REF-12345\n\n"
        "⚠️ استخدم رقماً وهمياً فقط، "
        "ولا ترسل رقم حوالة حقيقية."
    )

# استقبال الرقم المرجعي التجريبي ثم طلب اختيار البنك
async def receive_withdraw_demo_reference(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    # التأكد من أن البوت ينتظر الرقم المرجعي
    if not context.user_data.get("awaiting_withdraw_demo_reference"):
        return

    # قراءة الرقم المرجعي
    reference = update.message.text.strip()

    # التحقق من أن الرقم المرجعي غير فارغ
    if not reference:
        await update.message.reply_text(
            "⚠️ أدخل رقماً مرجعياً تجريبياً صحيحاً."
        )
        return

    # حفظ الرقم المرجعي في بيانات المحاكاة
    context.user_data["withdraw_demo_reference"] = reference

    # إيقاف انتظار الرقم المرجعي
    context.user_data["awaiting_withdraw_demo_reference"] = False

    # طلب اختيار البنك الذي سيظهر في ملخص المحاكاة
    await update.message.reply_text(
        "🏦 اختر البنك في محاكاة الاستلام:",
        reply_markup=withdraw_banks_menu()
    )
    
# استقبال معرّف الحساب الوهمي في محاكاة السحب
async def receive_withdraw_demo_account(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    # التأكد من أن البوت ينتظر معرّف الحساب
    if not context.user_data.get("awaiting_withdraw_demo_account"):
        return

    # قراءة معرّف الحساب الذي أدخله المستخدم
    account_id = update.message.text.strip()

    # التحقق من أن المعرّف ليس فارغاً
    if not account_id:
        await update.message.reply_text(
            "⚠️ أدخل معرّف حساب تجريبياً."
        )
        return

    # التحقق من أن المعرّف يبدأ بالبادئة التجريبية
    if not account_id.startswith("DEMO-"):
        await update.message.reply_text(
            "⚠️ استخدم معرّفاً تجريبياً يبدأ بـ DEMO-"
        )
        return

    # حفظ معرّف الحساب في بيانات المحاكاة
    context.user_data["withdraw_demo_account"] = account_id

    # إيقاف انتظار معرّف الحساب
    context.user_data["awaiting_withdraw_demo_account"] = False

    # إعلام المستخدم بنجاح استلام معرّف الحساب
    await update.message.reply_text(
        "✅ تم استلام معرّف الحساب التجريبي.\n"
        "📋 جارٍ تجهيز ملخص المحاكاة..."
    )

    # عرض الملخص النهائي لجميع خطوات المحاكاة
    await show_withdraw_demo_summary(update, context)
    
# إنشاء وعرض الملخص النهائي لمحاكاة السحب
async def show_withdraw_demo_summary(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    # الحصول على بيانات المحاكاة التي جمعناها سابقاً
    data = context.user_data

    # الحصول على اسم المستخدم في Telegram
    user_name = update.effective_user.full_name

    # قراءة بيانات العملة المشفرة والشبكة
    crypto_code = data.get("withdraw_crypto")
    network_code = data.get("withdraw_network")

    # قراءة بيانات البنك والعملة النقدية
    bank_code = data.get("withdraw_bank")
    fiat_code = data.get("withdraw_fiat")

    # قراءة كمية العملات الافتراضية
    crypto_amount = data.get("withdraw_demo_amount", 0)

    # قراءة معرّف الحساب والرقم المرجعي الوهميين
    account_id = data.get("withdraw_demo_account")
    reference = data.get("withdraw_demo_reference")

    # الحصول على أسعار العملات المشفرة الافتراضية بالدولار
    crypto_price = DEMO_CRYPTO_PRICES_USD.get(crypto_code)

    # الحصول على سعر تحويل الدولار للعملة النقدية
    exchange_rate = DEMO_EXCHANGE_RATES.get(fiat_code)

    # التأكد من توفر جميع البيانات والأسعار
    if (
        crypto_price is None
        or exchange_rate is None
        or not bank_code
        or not fiat_code
        or not account_id
    ):
        await update.effective_message.reply_text(
            "⚠️ تعذر إنشاء الملخص بسبب نقص بيانات المحاكاة."
        )
        return

    # حساب القيمة الافتراضية للعملات المشفرة بالدولار
    value_usd = crypto_amount * crypto_price

    # حساب القيمة الافتراضية بالعملة النقدية المختارة
    value_fiat = value_usd * exchange_rate

    # الحصول على الأسماء المعروضة للمستخدم
    crypto_name = CRYPTO_CURRENCIES.get(
        crypto_code, crypto_code
    )

    network_name = NETWORKS.get(
        network_code, network_code
    )

    bank_name = BANKS.get(
        bank_code, bank_code
    )

    fiat_name = CURRENCIES.get(
        fiat_code, fiat_code
    )

    # تنسيق الأرقام لتكون سهلة القراءة
    value_usd_text = f"{value_usd:,.2f}"
    value_fiat_text = f"{value_fiat:,.2f}"

    # إعداد رسالة الملخص النهائي
    summary = (
        "📋 ملخص محاكاة السحب والاستلام\n\n"
        f"👤 اسم المستخدم: {user_name}\n\n"
        f"🪙 العملة المشفرة: {crypto_name}\n"
        f"🌐 الشبكة: {network_name}\n"
        f"📦 الكمية الافتراضية: {crypto_amount:,.8f}\n\n"
        f"💵 القيمة الافتراضية بالدولار: "
        f"{value_usd_text} USD\n"
        f"💱 القيمة بالعملة المختارة: "
        f"{value_fiat_text} ({fiat_code})\n\n"
        f"🏦 البنك التجريبي: {bank_name}\n"
        f"💰 العملة المختارة: {fiat_name}\n"
        f"🧪 معرّف الحساب: {account_id}\n"
        f"🧾 الرقم المرجعي التجريبي: {reference}\n\n"
        "⚠️ جميع الأسعار والحسابات والبيانات افتراضية.\n"
        "هذه محاكاة تعليمية ولا تمثل إيداعاً أو حوالة حقيقية."
    )

    # إرسال الملخص النهائي للمستخدم
    await update.effective_message.reply_text(summary)
    
