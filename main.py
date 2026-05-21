from abc import ABC, abstractmethod

class Kaynak(ABC):
    def __init__(self, baslik, kayitNo):
        self._baslik = baslik
        self._kayitNo = kayitNo

    @property
    def baslik(self):
        return self._baslik

    @baslik.setter
    def baslik(self, yeni_deger):
        self._baslik = yeni_deger

    @property
    def kayitNo(self):
        return self._kayitNo

    @kayitNo.setter
    def kayitNo(self, yeni_deger):
        self._kayitNo = yeni_deger

class Kitap(Kaynak):
    def __init__(self, baslik, kayitNo, yazar_adi, sayfa):
        super().__init__(baslik, kayitNo)
        self._yazar_adi = yazar_adi
        self._sayfa = sayfa

    @property
    def yazar_adi(self):
        return self._yazar_adi

    @yazar_adi.setter
    def yazar_adi(self, val):
        self._yazar_adi = val

    @property
    def sayfa(self):
        return self._sayfa

    @sayfa.setter
    def sayfa(self, val):
        self._sayfa = val

    def __str__(self):
        return self.kayitNo + " - " + self.baslik + " (" + self.yazar_adi + ")"

class Dergi(Kaynak):
    def __init__(self, baslik, kayitNo, periyot, no):
        super().__init__(baslik, kayitNo)
        self._periyot = periyot
        self._no = no

    @property
    def periyot(self):
        return self._periyot

    @periyot.setter
    def periyot(self, val):
        self._periyot = val

    @property
    def no(self):
        return self._no

    @no.setter
    def no(self, val):
        self._no = val

    def __str__(self):
        return f"{self.kayitNo} nolu dergi: {self.baslik} - Dönem: {self.periyot}"

class Islem(ABC):
    @abstractmethod
    def ekle(self, nesne): pass

    @abstractmethod
    def sil(self, no): pass

    @abstractmethod
    def guncelle(self, no): pass

    @abstractmethod
    def listele(self): pass

class KitapIslem(Islem):
    def __init__(self):
        self.k_listesi = []

    def kitap_sayisi(self):
        print("Sistemdeki kitap sayisi:", len(self.k_listesi))

    def ekle(self, kitap):
        for k in self.k_listesi:
            if k.kayitNo == kitap.kayitNo:
                print("Hata: Bu numara baska bir kitapta var.")
                return
        self.k_listesi.append(kitap)
        print("Kitap basariyla eklendi.")
        self.kitap_sayisi()

    def sil(self, no):
        for i in range(len(self.k_listesi)):
            if self.k_listesi[i].kayitNo == no:
                del self.k_listesi[i]
                print("Kitap silindi")
                return
        print("Bulunamadi")

    def guncelle(self, no):
        for k in self.k_listesi:
            if k.kayitNo == no:
                y_baslik = input("Yeni baslik girin (degismeyecekse bos birak): ")
                if y_baslik != "":
                    k.baslik = y_baslik

                y_yazar = input("Yeni yazar: ")
                if y_yazar != "":
                    k.yazar_adi = y_yazar

                y_sayfa = input("Yeni sayfa: ")
                if y_sayfa != "":
                    k.sayfa = y_sayfa

                print("Guncelleme bitti.")
                return
        print("Kitap yok")

    def listele(self):
        if len(self.k_listesi) == 0:
            print("Kayıt bulunamadı.")
        else:
            for k in self.k_listesi:
                print(k)

class DergiIslem(Islem):
    def __init__(self):
        self.d_listesi = []

    def dergi_sayisi(self):
        print("Toplam dergi sayisi:", len(self.d_listesi))

    def ekle(self, dergi):
        for d in self.d_listesi:
            if d.kayitNo == dergi.kayitNo:
                print("Bu numara alinmis!")
                return
        self.d_listesi.append(dergi)
        print("Dergi eklendi.")
        self.dergi_sayisi()

    def sil(self, no):
        for d in self.d_listesi:
            if d.kayitNo == no:
                self.d_listesi.remove(d)
                print("Silindi.")
                return
        print("Dergi bulunamadi.")

    def guncelle(self, no):
        for d in self.d_listesi:
            if d.kayitNo == no:
                d.baslik = input("Yeni baslik: ") or d.baslik
                d.periyot = input("Yeni donem: ") or d.periyot
                d.no = input("Yeni sayi: ") or d.no
                print("Duzenlendi.")
                return
        print("Hata, dergi bulunamadi.")

    def listele(self):
        if not self.d_listesi:
            print("Kayıt bulunamadı.")
            return
        for d in self.d_listesi:
            print(d)

class Menu:
    def secenekleri_yazdir(self):
        print("\n1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Güncelle")
        print("4. Kitapları Listele")
        print("5. Dergi Ekle")
        print("6. Dergi Sil")
        print("7. Dergi Güncelle")
        print("8. Dergileri Listele")
        print("9. Çıkış")

if __name__ == "__main__":
    k_islem = KitapIslem()
    d_islem = DergiIslem()
    menu = Menu()

    while True:
        menu.secenekleri_yazdir()
        sec = input("Yapmak istediğiniz işlemi seçin (1-9): ")

        if sec == '1':
            b = input("Kitabın başlığını girin: ")
            n = input("Kitabın kayıt numarasını girin: ")
            y = input("Kitabın yazarını girin: ")
            s_str = input("Kitabın sayfa sayısını girin: ")
            try:
                s = int(s_str)
            except ValueError:
                s = s_str # Hata verirse string olarak kalsin
            k_islem.ekle(Kitap(b, n, y, s))
        elif sec == '2':
            n = input("Silinecek no: ")
            k_islem.sil(n)
        elif sec == '3':
            n = input("Guncellenecek no: ")
            k_islem.guncelle(n)
        elif sec == '4':
            k_islem.listele()
        elif sec == '5':
            b = input("Derginin basligi: ")
            n = input("Kayit no: ")
            p = input("Yayin donemi: ")
            no = input("Sayi: ")
            d_islem.ekle(Dergi(b, n, p, no))
        elif sec == '6':
            n = input("Silinecek no: ")
            d_islem.sil(n)
        elif sec == '7':
            n = input("Guncellenecek no: ")
            d_islem.guncelle(n)
        elif sec == '8':
            d_islem.listele()
        elif sec == '9':
            break
        else:
            print("Yanlis secim")