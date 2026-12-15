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

def crypto_currencies_menu():
    keyboard = [
        [InlineKeyboardButton("₿ Bitcoin (BTC)", callback_data="crypto_BTC")],
        [InlineKeyboardButton("♦️ Ethereum (ETH)", callback_data="crypto_ETH")],
        [InlineKeyboardButton("# USTD (USDT)", callback_data="crypto_USDT")],
    ]

    return InlineKeyboardMarkup(keyboard)

def crypto_networks_menu():
    keyboard = [
        [InlineKeyboardButton("TRC20 (تجريبي)", callback_data="network_TRC20")],
        [InlineKeyboardButton("Solana (تجريبي)", callback_data="network_SOL")],
        [InlineKeyboardButton("Ethereum ERC20 (تجريبي)", callback_data="network_ERC20")],
        [InlineKeyboardButton("BNB Smart Chain BEP20 (تجريبي)", callback_data="network_BEP20")],
    ]

    return InlineKeyboardMarkup(keyboard)