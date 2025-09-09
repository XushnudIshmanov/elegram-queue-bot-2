import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

API_TOKEN = "7628300511:AAFgECSQu_OGkRA2YH0J74a5UUW-I70MpU0"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

queue = []

main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Navbatga qo‘shilish", callback_data="join")],
    [InlineKeyboardButton(text="Navbatimni tekshirish", callback_data="check")],
    [InlineKeyboardButton(text="Navbatdan chiqish", callback_data="leave")],
    [InlineKeyboardButton(text="Navbatdagilar soni", callback_data="count")],
    [InlineKeyboardButton(text="Navbatdan o‘tish", callback_data="next")],
    [InlineKeyboardButton(text="ℹ️ Yordam", callback_data="help")],
])

@dp.message(F.text == "/start")
async def start_cmd(message: Message):
    await message.answer("Assalomu alaykum! Bu navbat bot.\nQuyidagi tugmalardan foydalaning:", reply_markup=main_menu)

@dp.callback_query()
async def handle_callback(call: CallbackQuery):
    user_id = call.from_user.id
    user_name = call.from_user.full_name

    if call.data == "join":
        if user_id not in queue:
            queue.append(user_id)
            pos = len(queue)
            await call.message.answer(f"{user_name}, siz navbatga qo‘shildingiz!\nSizning raqamingiz: {pos}")
            if pos == 1:
                await call.message.answer("Navbatingiz keldi!")
        else:
            await call.message.answer("Siz allaqachon navbatdasiz.")

    elif call.data == "check":
        if user_id in queue:
            pos = queue.index(user_id) + 1
            await call.message.answer(f"Sizning navbatingiz: {pos}\nSizdan oldinda {pos-1} ta odam bor.")
        else:
            await call.message.answer("Siz navbatda emassiz.")

    elif call.data == "leave":
        if user_id in queue:
            queue.remove(user_id)
            await call.message.answer("Siz navbatdan chiqdingiz.")
        else:
            await call.message.answer("Siz navbatda emassiz.")

    elif call.data == "count":
        await call.message.answer(f"Hozir navbatdagilar soni: {len(queue)}")

    elif call.data == "next":
        if queue and queue[0] == user_id:
            queue.pop(0)
            await call.message.answer("Siz navbatdan o‘tdingiz!")
            if queue:
                next_user = queue[0]
                await bot.send_message(next_user, "Navbatingiz keldi!")
        else:
            await call.message.answer("Siz hali navbat boshida emassiz.")

    elif call.data == "help":
        await call.message.answer("ℹ️ Yordam:\n\n- Navbatga qo‘shilish\n- Navbatimni tekshirish\n- Navbatdan chiqish\n- Navbatdagilar soni\n- Navbatdan o‘tish")

    await call.answer()

async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
