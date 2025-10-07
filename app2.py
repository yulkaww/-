import os
from dotenv import load_dotenv
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw, ImageFont
import io

class ImageBot:
    def __init__(self, token):
        self.token = token
        self.application = Application.builder().token(self.token).build()
        self.wait_comand()

    def wait_comand(self):
        self.application.add_handler(CommandHandler("start", self.start_message))
        self.application.add_handler(MessageHandler(filters.PHOTO, self.handle_photo))

    async def start_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        start_message = "Пришли мне фото и я сожму его в 2 раза"
        await update.message.reply_text(start_message)

    def compression(self,  image_bytes: bytes):
        image = Image.open(io.BytesIO(image_bytes))
        width, height = image.size
        new_image = Image.new("RGB", (width // 2 + 1, height // 2 + 1), color="white")
        flag = True
        try:
            for py in range(height - 1):
                for px in range(width - 1):
                    i = image.getpixel((px, py))
                    if flag:
                        new_image.putpixel((px//2, py//2), i)
                        flag = False
                        continue
                    if not flag:
                        flag = True
            output = io.BytesIO()
            new_image.save(output, format='JPEG')
            return output.getvalue()
        except Exception as e:
            print(f"Ошибка: {e}")



    async def handle_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            await update.message.reply_text("одну секунду....")
            photo_file = await update.message.photo[-1].get_file()
            image_bytes = await photo_file.download_as_bytearray()
            processed_image = self.compression(bytes(image_bytes))
            await update.message.reply_photo(
                photo=io.BytesIO(processed_image),
                caption=f"готово!"
            )
        except Exception as e:
            print(f"Ошибка: {e}")
            await update.message.reply_text("❌ Произошла ошибка при обработке изображения.")

    def run(self):
        print("Let s go!")
        self.application.run_polling()

def main():
    load_dotenv()
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not token:
        print("❌ Токен не найден! Убедитесь, что переменная окружения TELEGRAM_BOT_TOKEN установлена.")
        return
    bot = ImageBot(token)
    bot.run()

if __name__ == '__main__':
    main()