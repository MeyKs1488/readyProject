import asyncio
import os
import logging
from aiogram import Bot
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from scraper.browser import init_driver
from scraper.parser import parse_page
from config import (
    TELEGRAM_TOKEN, CHAT_ID, BASE_URL, 
    CATEGORY, CHECK_INTERVAL
)

# Налаштування логування
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("bot_log.txt"), logging.StreamHandler()]
)

bot = Bot(token=TELEGRAM_TOKEN)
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
    logging.info("🚀 Бот запущений!")
    
    while True:
        driver = None
        try:
            logging.info(f"🔎 Пошук...")
            driver = init_driver()
            driver.get(f"{BASE_URL}{CATEGORY}")
            
            await asyncio.sleep(12) 
            
            html = driver.page_source
            results = parse_page(html)
            
            new_items_count = 0
            for item in results:
                if item['link'] not in sent_ads:
                    keyboard = InlineKeyboardMarkup(inline_keyboard=[
                        [InlineKeyboardButton(text="🛒 Відкрити на OLX", url=item['link'])]
                    ])
                    
                    caption = (
                        f"<b>{item['title']}</b>\n\n"
                        f"💰 <b>Ціна:</b> {item['price']}\n"
                        f"📝 <b>Опис:</b> {item.get('description', 'Не вказано')}\n"
                    )

                    try:
                        if item.get('image') and item['image'].startswith('http'):
                            await bot.send_photo(chat_id=CHAT_ID, photo=item['image'], caption=caption, reply_markup=keyboard, parse_mode="HTML")
                        else:
                            await bot.send_message(chat_id=CHAT_ID, text=caption, reply_markup=keyboard, parse_mode="HTML")
                        
                        sent_ads.add(item['link'])
                        save_sent_ad(item['link'])
                        new_items_count += 1
                        await asyncio.sleep(3)
                        
                    except Exception as send_error:
                        logging.error(f"⚠️ Помилка відправки: {send_error}")

            logging.info(f"✅ Цикл завершено. Нових: {new_items_count}")

        except Exception as e:
            logging.error(f"❌ Помилка: {e}")
            await asyncio.sleep(60)
        finally:
            if driver:
                driver.quit()
        
        await asyncio.sleep(CHECK_INTERVAL)

async def main_entry():
    try:
        await run_parser()
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main_entry())
    except KeyboardInterrupt:
        logging.info("🛑 Зупинено.")