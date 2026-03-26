# Altın ve Döviz Fiyatları REST API & CLI

Bu uygulama, `canlidoviz.com` üzerinden Kapalı Çarşı altın ve güncel döviz fiyatlarını otomatik olarak çeken, hem bir **REST API** hem de bir **Terminal (CLI)** aracı sunan bir Python projesidir.

## 🚀 Özellikler
- **Hızlı ve Hafif:** Scrapling kütüphanesi sayesinde tarayıcı açmadan veri çeker.
- **Otomatik Güncelleme:** Veriler arka planda her 15 saniyede bir güncellenir.
- **API & CLI:** İster bir servis olarak kullanın, ister terminalden anlık takip edin.
- **Esnek Yapı:** Ortam değişkenleri (`.env`) ile yapılandırılabilir.

## 🛠 Kurulum

Uygulamayı çalıştırmak için bilgisayarınızda Python yüklü olmalıdır.

1.  **Gerekli kütüphaneleri kurun:**
    ```bash
    pip install scrapling fastapi uvicorn curl_cffi python-dotenv
    ```

2.  **Ortam Değişkenlerini Ayarlayın:**
    Proje ana dizininde bir `.env` dosyası oluşturun ve aşağıdaki satırı ekleyin:
    ```env
    URL=https://canlidoviz.com/altin-fiyatlari/kapali-carsi
    ```

## 📡 Çalıştırma Seçenekleri

### 1. REST API Olarak Başlatma
Uygulamayı bir web servisi olarak çalıştırmak için:
```bash
python main.py
```
- **Ana Sayfa:** `http://localhost:8000/`
- **Fiyat Listesi:** `http://localhost:8000/fiyatlar`

### 2. Terminalden Takip Etme (CLI)
Sadece terminal üzerinden fiyatları izlemek için:
```bash
python scrape_prices.py
```

## 📁 Dosya Yapısı
- `main.py`: FastAPI tabanlı REST API sunucusu.
- `scrape_prices.py`: Terminal üzerinden fiyat takibi yapan araç.
- `scraper.py`: Kazıma (scraping) mantığının ve ayarların bulunduğu merkezi dosya.
- `.env`: API URL'i gibi hassas ayarların tutulduğu dosya (GitHub'a yüklenmez).
- `.gitignore`: Gereksiz dosyaların ve `.env` dosyasının GitHub'a yüklenmesini engeller.
