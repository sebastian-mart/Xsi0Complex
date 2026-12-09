om = "X"
calculator = "0"
linii = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]


#Verifica daca X sau 0 are 3 in linie pe o tabla de 3x3
def castig(celule):
    for a, b, c in linii:
        if celule[a] in (om, calculator) and celule[a] == celule[b] == celule[c]:
            return celule[a]
    return ""


#Creeaza starea de inceput a jocului
def stare_initiala(cine_incepe):
    return {
        "tabla": [""] * 81,
        "mari": [""] * 9,
        "tinta": None,
        "jucator": cine_incepe,
    }


#Intoarce lista mutarilor valide
def actiuni(stare):
    if stare["tinta"] is None:
        table = [m for m in range(9) if stare["mari"][m] == ""]
    else:
        table = [stare["tinta"]]
    return [(m, c) for m in table for c in range(9) if stare["tabla"][m * 9 + c] == ""]


#Aplica o mutare si intoarce starea noua
def stare_succesoare(stare, actiune):
    m, c = actiune
    tabla = stare["tabla"][:]
    mari = stare["mari"][:]

    tabla[m * 9 + c] = stare["jucator"]
    mica = tabla[m * 9: m * 9 + 9]
    if castig(mica):
        mari[m] = castig(mica)
    elif "" not in mica:
        mari[m] = "R"

    if mari[c] == "":
        tinta = c
    else:
        tinta = None

    if stare["jucator"] == calculator:
        jucator = om
    else:
        jucator = calculator

    return {"tabla": tabla, "mari": mari, "tinta": tinta, "jucator": jucator}

def castigator(stare):
    return castig(stare["mari"])

def este_terminala(stare):
    return castigator(stare) != "" or "" not in stare["mari"]


# Numara liniile aproape castigate unde se face + pentru calculator si - pentru om
def amenintari(celule):
    total = 0
    for linie in linii:
        valori = [celule[i] for i in linie]
        if valori.count("") == 1:
            if valori.count(calculator) == 2:
                total += 1
            elif valori.count(om) == 2:
                total -= 1
    return total


# Scor pentru stare, unde pozitiv e bine pentru calculator si negativ pentru om
def evaluare(stare):
    mutari = 81 - stare["tabla"].count("")
    c = castigator(stare)
    if c == calculator:
        return 1000 - mutari
    if c == om:
        return -1000 + mutari
    if "" not in stare["mari"]:
        return 0

    scor = 0
    mari = stare["mari"]
    for m in range(9):
        if m == 4:
            valoare = 15
        else:
            valoare = 10

        if mari[m] == calculator:
            scor += valoare
        elif mari[m] == om:
            scor -= valoare
        elif mari[m] == "":
            scor += 2 * amenintari(stare["tabla"][m * 9: m * 9 + 9])
    scor += 30 * amenintari(mari)
    return scor