from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from config import NETWORKS 


def withdraw_crypto_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "₿ Bitcoin (BTC)",
                callback_data="withdraw_BTC"
            )
        ],
        [
            InlineKeyboardButton(
                "♦️ Ethereum (ETH)",
                callback_data="withdraw_ETH"
            )
        ],
        [
            InlineKeyboardButton(
                "₮ Tether (USDT)",
                callback_data="withdraw_USDT"
            )
        ],
    ]

    return InlineKeyboardMarkup(keyboard)

def withdraw_networks_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                NETWORKS[code],
                callback_data=f"withdraw_network_{code}"
            )
        ]
        for code in NETWORKS
    ]

    return InlineKeyboardMarkup(keyboard)

# إنشاء قائمة البنوك المتاحة في محاكاة السحب
def withdraw_banks_menu():

    # تجهيز أزرار البنوك التجريبية
    keyboard = [
        [
            InlineKeyboardButton(
                "🏦 بنك الكريمي (تجريبي)",
                callback_data="withdraw_bank_al_kuraimi"
            )
        ],
        [
            InlineKeyboardButton(
                "🏦 بنك عدن (تجريبي)",
                callback_data="withdraw_bank_aden_bank"
            )
        ],
    ]

    # إرجاع القائمة لعرضها داخل Telegram
    return InlineKeyboardMarkup(keyboard)

# إنشاء قائمة العملات النقدية المتاحة في محاكاة السحب
def withdraw_fiat_menu():

    # تجهيز أزرار العملات النقدية
    keyboard = [
        [
            InlineKeyboardButton(
                "💵 الدولار الأمريكي (USD)",
                callback_data="withdraw_fiat_USD"
            )
        ],
        [
            InlineKeyboardButton(
                "🇸🇦 الريال السعودي (SAR)",
                callback_data="withdraw_fiat_SAR"
            )
        ],
        [
            InlineKeyboardButton(
                "🇾🇪 الريال اليمني الجديد",
                callback_data="withdraw_fiat_YER_NEW"
            )
        ],
        [
            InlineKeyboardButton(
                "🇾🇪 الريال اليمني القديم",
                callback_data="withdraw_fiat_YER_OLD"
            )
        ],
    ]

    # إرجاع لوحة اختيار العملة
    return InlineKeyboardMarkup(keyboard)