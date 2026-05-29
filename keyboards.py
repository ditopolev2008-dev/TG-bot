from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

BTN_SERVICES = "Услуги"
BTN_PRICE = "Прайс"
BTN_BOOKING = "Запись"
BTN_CANCEL = "Отмена"
BTN_MAIN_MENU = "Главное меню"


def main_menu_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_SERVICES), KeyboardButton(text=BTN_PRICE)],
            [KeyboardButton(text=BTN_BOOKING)],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите раздел меню",
    )


def cancel_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=BTN_CANCEL)]],
        resize_keyboard=True,
    )
