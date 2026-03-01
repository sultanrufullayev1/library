# OOP Mini Kitabxana Sistemi
class Kitab:
    def __init__(self,ad,muellif):
        self.ad = ad
        self.muellif = muellif
        self.movcuddur = True
    def borc_ver(self):
        if self.movcuddur:
            self.movcuddur = False
            return True
        return False
    def qaytar(self):
        if not self.movcuddur:
            self.movcuddur = True
            return True
        return False
    def status_goster(self):
        if self.movcuddur:
            return "movcuddur"
        return "borcdadir"
    def _str_(self):
        return f"{self.ad} - {self.muellif}({self.status_goster()}) "
class Kitabxana:
    def __init__(self):
        self.kitablar = []
    def kitab_elave_et(self):
        ad = input("Kitabin adi: ")
        muellif = input("Muellifin adi: ")
        yeni_kitab = Kitab(ad,muellif)
        self. kitablar.append(yeni_kitab)
        print("Kitab elave edildi.")
    def  kitablari_goster(self):
         if len(self.kitablar) == 0:
             print("Kitabxana bosdur.")
             return
         for i in range(len(self.kitablar)):
             print(f"{i+1}.{self.kitablar[i]}")
    def kitab_borc_ver(self):
        self.kitablari_goster()
        if len(self.kitablar) == 0:
            return
        try:
            nomre = int(input("Borc verilecek kitabin nomresi:"))
            indeks = nomre - 1
            if self.kitablar[indeks].borc_ver():
                print("Kitab borc verildi.")
            else:
                print("Bu kitab artiq borcdadir.")
        except:
            print("Yanlis daxil etme.")
    def kitab_qaytar(self):
        self.kitablari_goster()
        if len(self.kitablar) == 0:
            return
        try:
            nomre = int(input("Qaytarilacaq kitabin nomresi: "))
            indeks = nomre - 1
            if self.kitablar[indeks].qaytar():
                print("Kitab borc verildi.")            
            else:
                print("Bu kitab artiq movcuddur.")
        except:
            print("Yanlis daxil etme.")
    def kitab_sil(self):
        self.kitablari_goster()
        if len(self.kitablar) == 0:
            return
        try:
            nomre = int(input("Silinecek kitabin nomresi: "))
            indeks = nomre - 1
            silinen = self.kitablar.pop(indeks)
            print("Silindi:",silinen.ad)
        except:
            print("Yanlis daxil etme.")
    def kitab_axtar(self):
        acar_soz = input("Axtarilacaq soz: ").lower()
        tapildi = False
        for kitab in self.kitablar:
            if acar_soz in kitab.ad.lower() or acar_soz in kitab.muellif.lower():
                print(kitab)
                tapildi =True
        if not tapildi:
            print("Hech bir netice tapilmadi.")
    def menyunu_goster(self):
        print("\nMini Kitabxana Sistemi")
        print("1.Kitab elave et")
        print("3.Kitabi borc ver")
        print("4.Kitabi qaytar")
        print("5.Kitabi sil")
        print("7.Cixis")
    def islet(self):
        while True:
            self.menyunu_goster()
            secim = input("Secim (1-7): ")
            if secim =="1":
                self.kitab_elave_et()
            elif secim == "2":
                self.kitablari_goster()
            elif secim == "3":
                self.kitab_borc_ver()
            elif secim == "4":
                self.kitab_qaytar()
            elif secim =="5":
                self.kitab_sil()
            elif secim == "6":
                self.kitab_axtar()
            elif secim == "7":
                print("Proqram baglandi.")
                break
            else:
                print("Yanlis secim.")
    def main():
        kitabxana = Kitabxana()
        kitabxana.islet()
    main()
                                                                                                 



          
            
        

    
        
