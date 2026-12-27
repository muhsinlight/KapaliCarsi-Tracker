import os
from scrapling.fetchers import Fetcher
from dotenv import load_dotenv

load_dotenv()

IZLENENLER = ["Gram Altın", "Çeyrek Altın", "Yarım Altın", "Ata Altın", "Dolar", "Euro", "İngiliz Sterlini", "Gümüş"]

def scrape():
    url = os.getenv("URL")
    if not url:
        print("Hata: URL environment variable not found.")
        return None
    try:
        response = Fetcher.get(url)
        rows = response.css('tr')
        results = {}
        for row in rows:
            name = row.css('span.table-name::text, span[itemprop="name"]::text').get()
            if name:
                name = name.strip()
                price = row.css('[dt="amount"]::text').get()
                if price:
                    # 'currency-list-row' (Kapalı Çarşı tablosu) olanları tercih et
                    is_premium = "currency-list-row" in (row.attrib.get("class", ""))
                    if name not in results or (is_premium and name in results):
                        results[name] = price.strip()
                    elif name not in results:
                        results[name] = price.strip()
        
        return [{"isim": k, "fiyat": v} for k, v in results.items()]
    except Exception as e:
        print(f"Hata: {e}")
        return None
