from telegram import KeyboardButton, ReplyKeyboardMarkup


# لوحة المستخدم العادي
def main_menu():
    keyboard = [
        [KeyboardButton("🆕 بدء عملية جديدة")],
        [KeyboardButton("💬 التواصل مع المشرف")]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        is_persistent=True
    )
    
    
# لوحة المسؤول الرئيسية
def admin_main_menu():
    keyboard = [
        [KeyboardButton("🆕 بدء عملية جديدة")],
        [KeyboardButton("💬 التواصل مع المشرف")],
        [KeyboardButton("⚙️ لوحة تحكم المسؤول")],
        [KeyboardButton("💱 إدارة أسعار العملات")],
        [KeyboardButton("₿ إدارة أسعار العملات المشفرة")],
        [KeyboardButton("➕ إضافة عملة جديدة")],
        [KeyboardButton("🏦 إدارة البنوك")]
    ]

    return ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True,
        is_persistent=True
    )