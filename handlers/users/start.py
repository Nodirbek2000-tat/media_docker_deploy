from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from aiogram.types import InputFile
from loader import dp, bot
from keyboards.default.defoult_media import keyboard


@dp.message_handler(CommandStart())
async def bot_start(message: types.Message):
    await message.answer(f"Assalomu alaykum, {message.from_user.full_name}!\n Siz bu botdan foydalanib turli turdagi "
                         f"rasm,video va musiqalarni yuklab olishingiz mumkin va bulardan foydalanish uchun "
                         f"pastdagi tugmalardan birini tanlang",reply_markup=keyboard)


@dp.message_handler(text="🏞Rasm topish")
async def send_local_photo(message: types.Message):
    file_path = 'media/rasm.jpg'  # media papkadagi rasm manzili
    rasm = InputFile(file_path)
    await bot.send_photo(chat_id=message.chat.id, photo=rasm, caption="xamilon rasmi")


@dp.message_handler(text="📹Video topish")
async def send_local_photo(message: types.Message):
    file_path = 'media/video.mp4'  # media papkadagi video manzili
    videolar = InputFile(file_path)
    await bot.send_video(chat_id=message.chat.id,video=videolar, caption="Bu video rataluile multfilmidan olingan")

@dp.message_handler(text="🎵Musiqa topish")
async def send_local_photo(message: types.Message):
    file_path = 'media/musiqa.mp3'  # media papkadagi musiqa manzili
    music= InputFile(file_path)
    await bot.send_audio(chat_id=message.chat.id,audio=music, caption="Bu musiqa juda yoqimli")


