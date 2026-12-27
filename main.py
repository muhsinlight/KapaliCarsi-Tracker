from fastapi import FastAPI
import asyncio
from datetime import datetime
import uvicorn
from contextlib import asynccontextmanager, suppress
from scraper import scrape, IZLENENLER

price_cache = {"last_update": None, "data": []}

async def update_prices_loop():
    while True:
        data = await asyncio.to_thread(scrape)
        if data:
            bulunanlar = {item['isim']: item['fiyat'] for item in data}
            filtered_data = [{"isim": h, "fiyat": bulunanlar[h]} for h in IZLENENLER if h in bulunanlar]
            price_cache["data"] = filtered_data
            price_cache["last_update"] = datetime.now().strftime("%H:%M:%S %d.%m.%Y")
        await asyncio.sleep(15)

@asynccontextmanager
async def lifespan(app: FastAPI):
    updater = asyncio.create_task(update_prices_loop())
    try:
        yield
    finally:
        updater.cancel()
        with suppress(asyncio.CancelledError):
            await updater

app = FastAPI(title="Altın ve Döviz Fiyatları API", lifespan=lifespan)

@app.get("/")
async def root():
    return {
        "mesaj": "Altın ve Döviz Fiyatları API",
        "durum": "Aktif",
        "servis_saati": datetime.now().strftime("%H:%M:%S"),
        "endpoints": {"get_prices": "/fiyatlar"}
    }

@app.get("/fiyatlar")
async def get_fiyatlar():
    return price_cache

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)