from src.api import time_series_daily
from src.transform import transform_data
from src.db import writedb
from src.analyses_graphics import analyses_graphics
import logging

# logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    try:
        logging.info("Program başladı.")
        raw_data = time_series_daily() #api.py dosyasındaki fonksiyonu çalıştır ve gelen ham veriyi raw_data'ya kaydet
        logging.info("API'dan veri çekildi..")
        df = transform_data(raw_data)  #transform.py dosyasında yazdığımız fonksiyona kaydettiğimiz raw_datayı ver ve df al.
        logging.info("Veri transform edildi..")
        writedb(df)                    #transform_data fonksiyonundan gelen df'i db.py'deki writedb() fonksiyonuna ver ve db'ye yaz.
        logging.info("Veriler Database'e yazıldı.")
        analyses_graphics()
        logging.info("Analiz edildi, grafik oluşturuldu.")

    except Exception as e:
        logging.info(f"Hata : {e}")

if __name__ == "__main__":
    main()

import sys
sys.exit(0)