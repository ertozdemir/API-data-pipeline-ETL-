from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, create_engine, UniqueConstraint, func
from sqlalchemy.orm import declarative_base, sessionmaker
import json

base = declarative_base()
#ORM'nin tabanı. Buradan aşağıdaki class'ları oluşturuyoruz.
class Trade(base):                  #trade adında bir class ve trade adında bir tablo oluşturduk.
    __tablename__ = "trade"         #class adıyla tablo adı aynı olmak zorunda değil.
    date = Column(DateTime, primary_key=True)
    open = Column(Float)
    high = Column(Float)            #Bunlar kolonlarımız. () içerisinde tipleri yazıyor. Float, string gibi.
    low = Column(Float)             #primary_key=True dediğimizde benzersiz olduğunu belirtiriz. Bu kolonlar boş olamaz ve herbiri farklıdır.
    close = Column(Float)
    volume = Column(Float)

    __table_args__ = (
        UniqueConstraint("date", name="uniq_date"),
    )                               #Primary_key ile benzer şekilde benzersiz olmasını sağlar. Ama beraber kullanımları gereksiz
                                    #PRIMARY_KEY = UNIQUECONSTRAINT + NOT NULL DATA


def writedb(df):
    global trade #trade fonksiyon dışında
    engine = create_engine('sqlite:///database/usatrade.db', echo=False)
# Engine --> python ile sql arasındaki köprü diyebiliriz. Echo=False ise arkada çalışan sql komutlarını gösterme demektir.
    base.metadata.create_all(engine)    # yukarıda tanımladığımız tabloyu fiziksel hale getirir. Zaten varsa dokunmaz.

    Session = sessionmaker(bind=engine)
    session = Session()

    # Database'deki en son tarihi al
    last_date = session.query(func.max(Trade.date)).scalar()

    # Sadece yeni verileri filtrele
    if last_date is not None:
        df_new = df[df["date"] > last_date]
    else:
        df_new = df

    if df_new.empty:
        print("Yeni veri yok, database güncel.")
        session.close()
        return

    for _, row in df_new.iterrows():
        trade = Trade(
            date=row["date"],
            open=row["open"],
            high=row["high"],
            low=row["low"],
            close=row["close"],
            volume=row["volume"],
        )
        session.add(trade)

    try:
        session.commit()
        print(f"{len(df_new)} yeni satır eklendi.")
    except Exception as e:
        session.rollback()
        print("Hata oluştu:", e)
    finally:
        session.close()


