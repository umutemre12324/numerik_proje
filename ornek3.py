import numpy as py
import matplotlib.pyplot as plt

def sabit_nokta_yontemi(g_fonksiyon,baslangıc_tahmini,tolerans,max_iterasyon):
    gecmis=[baslangıc_tahmini]
    x_eski=baslangıc_tahmini
    adım=1
    print(f"{'Adım:<20'} {'x_eski:<20 '} {'x_yeni(g(x)):<20'} {'hata:<20'}")
    print("-"*80)
    while adım <= max_iterasyon:
        x_yeni=g_fonksiyon(x_eski)
        gecmis.append(x_yeni)
        hata=abs(x_yeni-x_eski)
        print(f"{'adim:20'} {'x_eski:<20'} {'hata:20'}")
        if hata<tolerans:
         return x_yeni,gecmis
        x_eski=x_yeni
        adım=+1
        print("maksimum iterasyona ulaşıldı")
        return x_yeni, gecmis
    
def grafikciz_cobweb(g_fonksiyonu,baslangıc,kok,gecmis,baslik):
   minx=min(min(gecmis),baslangıc,kok) -0.5
   maxx=max(max(gecmis),baslangıc,kok) +0.5
   x_space= np.linspace(minx,maxx,400)
   
   y_g=g_fonksiyonu(x_space)

   y_x=x_space
   plt.plot(x_space,y_g,label='g(x) eğrisi',color='blue')
   