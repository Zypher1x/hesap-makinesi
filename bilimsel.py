
import math

def ussu_alma(sayi, us):
    return sayi ** us

def kare_kok(sayi):
    return math.sqrt(sayi)

def yuzde(sayi, yuzde):
    return sayi * yuzde / 100


def sin(aci1, aci2, aci3):
    aci1 = math.radians(aci1)
    aci2 = math.radians(aci2)
    aci3 = math.radians(aci3)

    sin1 = round(math.sin(aci1), 4)
    sin2 = round(math.sin(aci2), 4)
    sin3 = round(math.sin(aci3), 4)

    return sin1, sin2, sin3

def cos(aci1, aci2, aci3):
    aci1 = math.radians(aci1)
    aci2 = math.radians(aci2)
    aci3 = math.radians(aci3)

    cos1 = round(math.cos(aci1), 4)
    cos2 = round(math.cos(aci2), 4)
    cos3 = round(math.cos(aci3), 4)

    return cos1, cos2, cos3

def tan(aci1, aci2, aci3):
    if (aci1 - 90) % 180 == 0 or (aci2 - 90) % 180 == 0 or (aci3 - 90) % 180 == 0:
        raise ValueError("Bu açı için tanımsız!")

    aci1 = math.radians(aci1)
    aci2 = math.radians(aci2)
    aci3 = math.radians(aci3)

    tan1 = round(math.tan(aci1), 4)
    tan2 = round(math.tan(aci2), 4)
    tan3 = round(math.tan(aci3), 4)

    return tan1, tan2, tan3

def cot(aci1, aci2, aci3):
    if aci1 % 180 == 0 or aci2 % 180 == 0 or aci3 % 180 == 0:
        raise ValueError("Bu açı için tanımsız!")

    aci1 = math.radians(aci1)
    aci2 = math.radians(aci2)
    aci3 = math.radians(aci3)

    cot1 = round(1 / math.tan(aci1), 4)
    cot2 = round(1 / math.tan(aci2), 4)
    cot3 = round(1 / math.tan(aci3), 4)

    return cot1, cot2, cot3
