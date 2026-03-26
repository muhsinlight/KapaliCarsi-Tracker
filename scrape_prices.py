import time
from datetime import datetime
from scraper import scrape, IZLENENLER

if __name__ == "__main__":
    print("Doğrulanmış fiyat takibi başlatıldı (Kapalı Çarşı baz alınır)...")
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")
        data = scrape()
        if isinstance(data, list):
            print(f"\n--- Güncelleme Zamanı: {current_time} ---")
            print(f"{'VARLIK ADI':<20} | {'FİYAT':<10}")
            print("-" * 35)
            bulunanlar = {item['isim']: item['fiyat'] for item in data}
            for hedef in IZLENENLER:
                if hedef in bulunanlar:
                    print(f"{hedef:<20} | {bulunanlar[hedef]:<10}")
        else:
            print(f"Hata: Veri çekilemedi.")
        time.sleep(15)
