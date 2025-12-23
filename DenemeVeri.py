import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://covid19.saglik.gov.tr/"


response = requests.get(URL)

if response.status_code != 200:
    print("Veri çekilemedi")
    exit()

print("Veri çekilebilir")


soup = BeautifulSoup(response.content, "html.parser")


kartlar = soup.find_all("div", class_="covid_haftalik_veriler_list")

aktif_ay = None
aylik_veriler = {}


for kart in kartlar:

   
    if kart.find("h2", class_="baslik_001"):
        aktif_ay = kart.find("h2", class_="baslik_001").text.strip()
        aylik_veriler[aktif_ay] = {}

   
    elif kart.find("h3") and kart.find("h4"):
        baslik = kart.find("h3").text.strip()
        deger = kart.find("h4").text.strip()

        if aktif_ay is not None:
            aylik_veriler[aktif_ay][baslik] = deger




satirlar = []

for ay, veriler in aylik_veriler.items():
    satirlar.append({
        "Ay": ay,
        "VAKA SAYISI": int(veriler.get("VAKA SAYISI", "0").replace(".", "")),
        "VEFAT SAYISI": int(veriler.get("VEFAT SAYISI", "0").replace(".", "")),
        "TOPLAM VAKA SAYISI": int(veriler.get("TOPLAM VAKA SAYISI", "0").replace(".", "")),
        "TOPLAM VEFAT SAYISI": int(veriler.get("TOPLAM VEFAT SAYISI", "0").replace(".", ""))
    })


df = pd.DataFrame(satirlar)

df.to_excel("covid_aylik_veriler.xlsx", index=False)

print("Excel dosyası oluşturuldu")
