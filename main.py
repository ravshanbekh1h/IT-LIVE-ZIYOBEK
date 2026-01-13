import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import menu, kurslar
load_dotenv()


TOKEN =os.getenv("BOT_TOKEN")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Assalomu aleykum {message.from_user.full_name}",reply_markup=menu)


@dp.message(F.text=="🏫 IT live haqida")
async def info(msg:Message):
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")


@dp.message(F.text=="📚 Kusrlar")
async def info_courses(msg:Message):
    await msg.answer("Bizning kurslar",reply_markup=kurslar)


@dp.message(F.text=="🔙 Orqaga")
async def back(msg:Message):
    await msg.answer("Asosiy menyu",reply_markup=menu)

@dp.message(F.text=="📍 Lokatsiyamiz")
async def send_location(msg:Message):
    await msg.answer("Bizning lokatsiyamiz.")
    await msg.answer_location(40.49740685320598, 68.76730580787807)


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
