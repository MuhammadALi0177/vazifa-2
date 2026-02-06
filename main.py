class Mashina():
    def __init__(self, model, rangi, yoqilgi, yili, narxi):
        self.model = model
        self.rangi = rangi
        self.balon = True
        self.yoqilgi = yoqilgi
        self.yili = yili
        self.narxi = narxi
    

    def tezligi(self):
        if self.yoqilgi in ["Benzin", "Elektir"]:
            print(f"{self.model} ushbu model 100km/s tezlikka 1.3 sekund da erishadi")
        elif self.yoqilgi in ["Gibrid"]:  
            print(f"{self.model} ushbu model 100km/s tezlikka 2 sekund da erishadi")  
            
    
    def natija(self):
        if 2020 <= self.yili <= 2026:
           return self.narxi -2000       
        elif 2015 <= self.yili <= 2019:
           return self.narxi -4000
        elif 2010 <= self.yili <= 2014:
           return self.narxi -60000
        else:
            return "Malumot Kelmadi !!"
                 
                
Li = Mashina(model='li 9', rangi="Qora", yoqilgi="Elektir", narxi=90000, yili=2025)

Gelik = Mashina(model='Mercedens Benz', rangi="Qora", yoqilgi="Benzin", narxi=300000, yili=2012)

Byd = Mashina(model='Champion', rangi="Seriy", yoqilgi="Gibrid", narxi=30000, yili=2019)


print(Li.natija())