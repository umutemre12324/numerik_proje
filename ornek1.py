import numpy as np
import matplotlib.pyplot as plt
import math

# İkiye bölme yöntemi
def ikiye_bolme_yontemi(fonksiyon, alt_sinir, ust_sinir, tolerans, max_iterasyon=100):
    if fonksiyon(alt_sinir) * fonksiyon(ust_sinir) > 0:
        print("Zıt işaretli olmadığından iterasyon yapılmaz")
        return None, []

    gecmis = []  # Adımları kaydedelim
    adim_sayisi = 1

    while adim_sayisi <= max_iterasyon:
        kok = (alt_sinir + ust_sinir) / 2
        gecmis.append(kok)
        hata = (ust_sinir - alt_sinir) / 2

        if fonksiyon(kok) == 0 or hata < tolerans:
            return kok, gecmis

        if fonksiyon(kok) * fonksiyon(alt_sinir) < 0:
            ust_sinir = kok
        else:
            alt_sinir = kok  # Bu satır senin kodunda yanlış yazılmıştı

        adim_sayisi += 1

    print("Maksimum iterasyon sayısına ulaşıldı")
    return kok, gecmis

# Grafik çizme fonksiyonu
def grafik_ciz(fonksiyon, alt_sinir, ust_sinir, gecmis):
    x = np.linspace(alt_sinir, ust_sinir, 500)
    y = fonksiyon(x)

    plt.figure(figsize=(10,6))
    plt.plot(x, y, label="f(x)")
    plt.axhline(0, color="black", linewidth=1)  

    
    for i, kok in enumerate(gecmis):
        plt.plot(kok, fonksiyon(kok), "ro")
        plt.text(kok, fonksiyon(kok), f"{i+1}", fontsize=9, color="red")

    plt.title("İkiye Bölme Yöntemi")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    
    f = lambda x: x * np.exp(x) - 1
    alt, ust = 0, 3.5
    tol = 1e-5

    kok, gecmis = ikiye_bolme_yontemi(f, alt, ust, tol)
    print("Bulunan kök:", kok)
    print("İterasyon adımları:", gecmis)

    grafik_ciz(f, alt, ust, gecmis)


