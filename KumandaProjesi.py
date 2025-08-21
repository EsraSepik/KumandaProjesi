import random
import time

class Kumanda:
    ## Constructor
    def __init__(self, tv_durum="Kapalı", tv_ses=0, kanal_listesi=["Trt"], kanal="Trt"):
        self.tv_durum = tv_durum
        self.tv_ses = tv_ses
        self.kanal_listesi = kanal_listesi
        self.kanal = kanal

    def tv_ac(self):
        if self.tv_durum == "Açık":
            print("Televizyon zaten açık")
        else:
            print("Televizyon Açılıyor...")
            self.tv_durum = "Açık"

    def tv_kapat(self):
        if self.tv_durum == "Kapalı":
            print("Televizyon zaten kapalı")
        else:
            print("Televizyon Kapanıyor...")
            self.tv_durum = "Kapalı"

    def ses_ayarları(self):
        while True:
            cevap = input("Sesi azalt: '<'\nSesi arttır: '>'\nÇıkış: çıkış\n")

            if cevap == "<":
                if self.tv_ses > 0:
                    self.tv_ses -= 1
                    print("Ses:", self.tv_ses)
                else:
                    print("Ses zaten en düşük seviyede.")
            elif cevap == ">":
                if self.tv_ses < 100:
                    self.tv_ses += 1
                    print("Ses:", self.tv_ses)
                else:
                    print("Ses zaten en yüksek seviyede.")
            else:
                print("Ses Güncellendi:", self.tv_ses)
                break

    def kanal_ekle(self, Kanal_ismi):
        print("Kanal ekleniyor..")
        time.sleep(1)
        self.kanal_listesi.append(Kanal_ismi)

    def rastgele_kanal(self):
        rastgele = random.randint(0, len(self.kanal_listesi) - 1)
        self.kanal = self.kanal_listesi[rastgele]
        print("Şu anki Kanal:", self.kanal)

    def __len__(self):
        return len(self.kanal_listesi)

    def __str__(self):
        return "Tv durumu: {}\nTv ses: {}\nKanal Listesi: {}\nŞuanki kanal: {}\n".format(self.tv_durum, self.tv_ses, self.kanal_listesi, self.kanal)

# Ana kod
kumanda = Kumanda()

print("""
Televizyon Uygulaması:

1. Tv aç
2. Tv kapat
3. Ses ayarları
4. Kanal Ekle
5. Kanal Sayısını Öğrenme
6. Rastgele Kanala Geçme
7. Televizyon Bilgileri

Çıkmak için q'ya basın.
""")

while True:
    işlem = input("İşlemi seçiniz: ")

    if işlem == "q":
        print("Programdan çıkılıyor..")
        break
    elif işlem == "1":
        kumanda.tv_ac()
    elif işlem == "2":
        kumanda.tv_kapat()
    elif işlem == "3":
        kumanda.ses_ayarları()
    elif işlem == "4":
        kanal_isimleri = input("Kanal isimlerini ',' ile ayırarak giriniz: ")
        kanal_listesi = kanal_isimleri.split(",")

        for eklenecekler in kanal_listesi:
            kumanda.kanal_ekle(eklenecekler)
    elif işlem == "5":
        print("Kanal Sayısı:", len(kumanda))
    elif işlem == "6":
        kumanda.rastgele_kanal()
    elif işlem == "7":
        print(kumanda)
    else:
        print("Geçersiz işlem....")
