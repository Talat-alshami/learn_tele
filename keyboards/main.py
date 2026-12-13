from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "📥 إيداع",
                callback_data="deposit"
            )
        ],
        [
            InlineKeyboardButton(
                "📤 سحب",
                callback_data="withdraw"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)