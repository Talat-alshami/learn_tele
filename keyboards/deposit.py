from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def deposit_banks_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "بنك الكريمي (تجريبي)",
                callback_data="bank_al_kuraimi"
            )
        ],
        [
            InlineKeyboardButton(
                "بنك عدن (تجريبي)",
                callback_data="bank_aden"
            )
        ],
        [
            InlineKeyboardButton(
                "⬅️ العودة للقائمة الرئيسية",
                callback_data="back_main"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)
def deposit_currencies_menu():
    keyboard = [
        [InlineKeyboardButton("الدولار الأمريكي (تجريبي)", callback_data="currency_USD")],
        [InlineKeyboardButton("الريال السعودي (تجريبي)", callback_data="currency_SAR")],
        [InlineKeyboardButton("الريال اليمني الجديد (تجريبي)", callback_data="currency_YER_NEW")],
        [InlineKeyboardButton("الريال اليمني القديم (تجريبي)", callback_data="currency_YER_OLD")],
        [InlineKeyboardButton("⬅️ العودة للبنوك", callback_data="deposit")]
    ]
    return InlineKeyboardMarkup(keyboard)