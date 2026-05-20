import numpy as py
import matplotlib.pyplot as plt

def regula_falsi_yontemi(fonksiyon,alt_sinir,ust_sinir,tolerans,max_iterasyon=100):
    fa=fonksiyon(alt_sinir)
    fb=fonksiyon(ust_sinir)
    if fa * fb >0:
        print("iterasyon yapılamaz")
        return None, []
    gecmis=[]
    adim_sayisi= 1
    print(f"{'Adım:': <10} {'alt_sinir (a)'} {'ust_sinir (b)'} {'yeni kok (c)'} {'f(c)'}")
    print("-"*80)
    c=alt_sinir
    while adim_sayisi <= max_iterasyon:
        c= (alt_sinir*fb-ust_sinir*fa)/(fb-fa)
        fc=fonksiyon(c)
        gecmis.append(c)
        print(f"{'adim_sayisi:<10'} {'alt_sinir:<10'} {'ust_sinir:<10'} {'c:<20'} {'fc:<20'}")
        if abs(fc)< tolerans:
            return c,gecmis
        if fa*fc<0:
            ust_sinir=c
            fb=fc
        else:
            alt_sinir=c
            fa=fc
            adim_sayisi+=1
            print("makismum iterasyona ulaşıldı")
            return c, gecmis   
        
def f3(x):
    return x**3 - 2*x - 5


alt_sinir = 2
ust_sinir = 3
tolerans = 1e-3
kok3,gecmis3=regula_falsi_yontemi(f3,alt_sinir,tolerans,100)
print("bulunan kök:",kok3)
print("Regula falsi iterasyon sayısı:", len(gecmis3))

