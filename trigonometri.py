import math

def acilari_kontrol(aci1, aci2, aci3):

    toplam = aci1 + aci2 + aci3

    if aci1 <= 0 or aci2 <= 0 or aci3 <= 0:
        return False

    if round(toplam, 2) != 180:
        return False

    return True

def kenarlari_kontrol(kenar1, kenar2, hipotenus):
    if kenar1 <= 0 or kenar2 <= 0 or hipotenus <= 0:
        return False

    if round(kenar1 ** 2 + kenar2 ** 2, 4) != round(hipotenus ** 2, 4):
        return False

    return True

def ucgen_koordinatlari(aci, genislik=200):
    yukseklik = math.tan(math.radians(aci)) * genislik

    return (50, 250), (50 + genislik, 250), (50, 250 - yukseklik)

print(ucgen_koordinatlari(45))