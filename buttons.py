from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🏫 IT live haqida")],
    [KeyboardButton(text="📚 Kusrlar"),KeyboardButton(text="👨‍🏫 Mentorlar")],
    [KeyboardButton(text="📞 Raqam qoldirish",request_contact=True),KeyboardButton(text="📍 Lokatsiyamiz")]

],resize_keyboard=True)

kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🤖 Robototexnika"),KeyboardButton(text="🧑‍💻 Foundation")],
    [KeyboardButton(text="🌐 Frontend"),KeyboardButton(text="🧑‍💼 Backend")],
    [KeyboardButton(text="🏕️ Grafik dizayn"),KeyboardButton(text="🧮 Buxgalteriya")],
    [KeyboardButton(text="🔙 Orqaga")]

],resize_keyboard=True)