import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = ""


answer_question = [
    ["Where does the name “Python” come from?",
     "A) A British comedy show",
     "B) An ancient Greek word",
     "C) A type of snake",
     "D) A computer scientist’s name"],

    ["JavaScript’da map() metodi nima qiladi?",
     "A) Har bir element ustida amal bajarib yangi massiv qaytaradi",
     "B) Massivni o‘zgartiradi",
     "C) Elementlarni o‘chiradi",
     "D) Faqat bitta elementni qaytaradi"],

    ["HTML’da <a> tegi nima uchun ishlatiladi?",
     "A) Havola (link) yaratish uchun",
     "B) Rasm qo‘shish uchun",
     "C) Jadval yaratish uchun",
     "D) Matnni qalin qilish uchun"],

    ["React’da useState nima vazifa bajaradi?",
     "A) Komponent ichida holat (state) saqlash uchun",
     "B) API chaqirish uchun",
     "C) Sahifani yangilash uchun",
     "D) CSS yozish uchun"]
]



bot = Bot(token=TOKEN)
dp = Dispatcher()



@dp.message(Command("question"))
async def start_handler(message: types.Message):
    random_number = random.randint(0, 3)
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=answer_question[random_number][1]), KeyboardButton(text=answer_question[random_number][2])],
            [KeyboardButton(text=answer_question[random_number][3]), KeyboardButton(text=answer_question[random_number][4])],
        ],
        resize_keyboard=True
    )
    await message.answer(answer_question[random_number][0], reply_markup=keyboard
    )


@dp.message()
async def answer_check(message: types.Message):
    right = []
    for i in range(0, 4):
        right.append((answer_question[i][1]))
    if message.text in right:
        await message.answer("✅ To‘g‘ri!")
    else:
        await message.answer("❌ Xato\nqaytadan urinib ko‘ring")



async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())