import time
import requests

from config import *

TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

# Son 1 saatte oluşan sinyalleri burada tutacağız
signal_history = {}

def telegram(text):
    try:
        requests.post(
            TELEGRAM_URL,
            data={
                "chat_id": CHAT_ID,
                "text": text
            },
            timeout=15
        )
    except Exception as e:
        print("Telegram Hatası:", e)


def main():

    telegram("🚀 Signal Bot başlatıldı.")

    while True:
        try:
            print("Piyasa kontrol ediliyor...")

            # Şimdilik burada sadece çalıştığını test ediyoruz.
            # Bir sonraki adımda Binance verisini buraya ekleyeceğiz.

        except Exception as e:
            print("Hata:", e)

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
