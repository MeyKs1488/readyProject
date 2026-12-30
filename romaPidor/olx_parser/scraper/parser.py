from bs4 import BeautifulSoup

def parse_page(html):
    soup = BeautifulSoup(html, 'html.parser')
    results = []

    # Знаходимо всі картки оголошень
    items = soup.find_all('div', {'data-cy': 'l-card'})

    for item in items:
        try:
            image_el = item.find('img')
            image_url = image_el.get('data-src') or image_el.get('src') if image_el else None
            # 1. Посилання (важливо для ідентифікації)
            link_el = item.find('a')
            if not link_el: continue
            link = "https://www.olx.ua" + link_el['href'] if link_el['href'].startswith('/') else link_el['href']

            # 2. НАЗВА (Покращений пошук)
            # Шукаємо в h6, потім в u, потім за специфічними класами заголовків
            title_el = item.find('h6') or \
                       item.find('u') or \
                       item.find('h4') or \
                       item.find(class_='css-169999') or \
                       item.find(class_='css-1p6f343')
            
            title = title_el.get_text().strip() if title_el else "Назва не знайдена"

            # 3. ЦІНА
            price_el = item.find('p', {'data-testid': 'ad-price'}) or \
                       item.find('p', {'data-cy': 'ad-price'}) or \
                       item.find(class_='css-13u8714')
            price = price_el.get_text(separator=" ").strip() if price_el else "Ціна не вказана"

            # 4. ОПИС (Короткий опис з картки)
            # Шукаємо блок, який містить опис або місцезнаходження
            description_el = item.find('p', {'data-testid': 'location-date'}) or \
                            item.find(class_='css-1m3mubf')
            description = description_el.get_text().strip() if description_el else "Опис відсутній"

            results.append({
                'title': title,
                'price': price,
                'description': description,
                'link': link,
                'image': image_url # Нове поле
})
        except Exception as e:
            print(f"⚠️ Помилка елемента: {e}")
            continue

    return results



# taskkill /F /IM chrome.exe /T