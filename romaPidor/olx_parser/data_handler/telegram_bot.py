import asyncio
import os
import logging
from aiogram import Bot, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from scraper.browser import init_driver
from scraper.parser import parse_page
from config import (
    TELEGRAM_TOKEN, CHAT_ID, BASE_URL, 
    CATEGORY, CHECK_INTERVAL
)

# 1. Налаштування логування (записує події у файл і консоль)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("bot_log.txt"), logging.StreamHandler()]
)

# Створюємо об'єкт бота
bot = Bot(token=TELEGRAM_TOKEN)

# Файл для збереження відправлених посилань (Захист від дублікатів)
DB_FILE = "sent_ads.txt"

def load_sent_ads():
    if not os.path.exists(DB_FILE):
        return set()
    with open(DB_FILE, "r") as f:
        return set(line.strip() for line in f)

def save_sent_ad(link):
    with open(DB_FILE, "a") as f:
        f.write(link + "\n")

async def run_parser():
    sent_ads = load_sent_ads()
    logging.info("🚀 Бот запущений і готовий до моніторингу RTX 4070 Ti!")
    
    while True:
        driver = None
        try:
            logging.info(f"🔎 Починаю пошук нових оголошень...")
            driver = init_driver()
            
            url = f"{BASE_URL}{CATEGORY}"
            driver.get(url)
            
            # Очікування завантаження (імітація людини)
            await asyncio.sleep(12) 
            
            html = driver.page_source
            results = parse_page(html)
            
            new_items_count = 0
            
            for item in results:
                # ПЕРЕВІРКА НА ДУБЛІКАТИ
                if item['link'] not in sent_ads:
                    # Створюємо кнопку під повідомленням
                    keyboard = InlineKeyboardMarkup(inline_keyboard=[
                        [InlineKeyboardButton(text="🛒 Відкрити на OLX", url=item['link'])]
                    ])
                    
                    # Формуємо текст
                    caption = (
                        f"<b>{item['title']}</b>\n\n"
                        f"💰 <b>Ціна:</b> {item['price']}\n"
                        f"📝 <b>Опис:</b> {item.get('description', 'Не вказано')}\n"
                    )

                    try:
                        # Відправка з фото (якщо воно є)
                        if item.get('image') and item['image'].startswith('http'):
                            await bot.send_photo(
                                chat_id=CHAT_ID,
                                photo=item['image'],
                                caption=caption,
                                reply_markup=keyboard,
                                parse_mode="HTML"
                            )
                        else:
                            # Якщо фото немає — просто текст
                            await bot.send_message(
                                chat_id=CHAT_ID,
                                text=caption + f"\n🔗 <a href='{item['link']}'>Посилання</a>",
                                reply_markup=keyboard,
                                parse_mode="HTML",
                                disable_web_page_preview=False
                            )
                        
                        # Зберігаємо в базу, щоб не слати повторно
                        sent_ads.add(item['link'])
                        save_sent_ad(item['link'])
                        new_items_count += 1
                        
                        # Коротка пауза між повідомленнями (Flood limit)
                        await asyncio.sleep(3)
                        
                    except Exception as send_error:
                        logging.error(f"⚠️ Не вдалося надіслати повідомлення: {send_error}")

            logging.info(f"✅ Цикл завершено. Знайдено нових: {new_items_count}")

        except Exception as e:
            logging.error(f"❌ Помилка в циклі: {e}")
            await asyncio.sleep(60) # Спимо хвилину при помилці і пробуємо знову
            
        finally:
            if driver:
                driver.quit()
        
        logging.info(f"💤 Очікування {CHECK_INTERVAL} секунд...")
        await asyncio.sleep(CHECK_INTERVAL)

async def main():
    try:
        await run_parser()
    finally:
        # Закриваємо сесію бота при виключенні
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("🛑 Бот зупинений користувачем.")