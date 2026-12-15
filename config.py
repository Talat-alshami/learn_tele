# إعدادات البوت

APP_NAME = "Telegram Demo Bot"

# وضع التشغيل
DEMO_MODE = True

# عمولة افتراضية للمحاكاة فقط
DEMO_FEE_PERCENT = 5.0

# البنوك التجريبية
BANKS = {
    "al_kuraimi": "بنك الكريمي (تجريبي)",
    "aden_bank": "بنك عدن (تجريبي)",
}

# العملات المحلية التجريبية
CURRENCIES = {
    "YER_NEW": "الريال اليمني الجديد",
    "YER_OLD": "الريال اليمني القديم",
    "SAR": "الريال السعودي",
    "USD": "الدولار الأمريكي",
}

# العملة المشفرة المستخدمة في واجهة المحاكاة
CRYPTO_CURRENCIES = {
    "USDT": "USDT - (تجريبي)",
    "BTC:": "Bitcoin - (تجريبي)",
    "ETH": "Ethereum - (تجريبي)",
}

# أسماء الشبكات للعرض التجريبي فقط
NETWORKS = {
    "TRC20": "TRC20 (تجريبية)",
    "SOL": "Solana (تجريبية)",
    "ERC20": "Ethereum ERC20 (تجريبية)",
    "BEP20": "BNB Smart Chain BEP20 (تجريبية)",
}

# أسعار صرف وهمية للاختبار.
# هذه القيم ليست أسعار سوق أو أسعاراً قابلة للاستخدام.
DEMO_EXCHANGE_RATES = {
    "YER_NEW": 250.0,
    "YER_OLD": 500.0,
    "SAR": 3.75,
    "USD": 1.0,
}

# بيانات الحسابات الوهمية
DEMO_ACCOUNTS = {
    "al_kuraimi": {
        "USD": "DEMO-KURAIMI-001",
        "YER_NEW": "DEMO-KURAIMI-002",
        "YER_OLD": "DEMO-KURAIMI-003",
        "SAR": "DEMO-KURAIMI-004",
    },
    "aden_bank": {
        "USD": "DEMO-ADEN-001",
        "YER_NEW": "DEMO-ADEN-002",
        "YER_OLD": "DEMO-ADEN-003",
        "SAR": "DEMO-ADEN-004",
    },
}

DEMO_CRYPTO_PRICES_USD = {
    "BTC": 90000.0,
    "ETH": 3000.0,
    "USDT": 1.0,
}

ADMIN_USERNAME = "YourAdminUsername"