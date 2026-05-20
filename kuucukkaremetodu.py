import numpy as py 
import matplotlib.pyplot as plt

def ikiye_bolne_yontemi(fonksiyon, alt_sinir, ust_sinir,tolerans,max_iterasyon=100):
    if fonksiyon(alt_sinir)*fonksiyon(ust_sinir) > 0:
      print("zıt işaretli olmadığından iterasyoon yapılmaz")
      return None ,[]
    
    gecmis=[]#adımları kaydedelim 
    adim_sayisi=1
    kok= alt_sinir
    while adim_sayisi <= max_iterasyon:
       kok=(alt_sinir + ust_sinir)/2
       gecmis.append(kok)
       hata=(ust_sinir-alt_sinir)/2
       if fonksiyon(kok) ==0 or hata <tolerans:
          return kok, gecmis
       if fonksiyon(kok)*fonksiyon(alt_sinir)<0:
          ust_sinir=kok
       else: 
          kok =alt_sinir   