import tkinter as tk
import joc
import alfabeta

L = 56   # latura casuta
CULORI = {joc.om: "#2a5bd7", joc.calculator: "#d63a3a"}
FUNDAL = {joc.om: "#e3ebfb", joc.calculator: "#fbe4e4", "R": "#eeeeee", "permis": "#fff4c2"}

stare = None
ultima = None   # ultima mutare a calculatorului, ca sa o vada omul


def joc_nou():
    global stare, ultima
    stare = joc.stare_initiala(joc.om if incepe.get() == "Om" else joc.calculator)
    ultima = None
    deseneaza()
    if stare["jucator"] == joc.calculator:
        fereastra.after(50, mutare_calculator)


def click(event):
    global stare
    if joc.este_terminala(stare) or stare["jucator"] != joc.om:
        return
    r, k = event.y // L, event.x // L
    actiune = ((r // 3) * 3 + k // 3, (r % 3) * 3 + k % 3)   # (tabla mica, casuta)
    if actiune not in joc.actiuni(stare):
        return
    stare = joc.stare_succesoare(stare, actiune)
    deseneaza()
    if not joc.este_terminala(stare):
        fereastra.after(50, mutare_calculator)   # asteptare redesenare fereastra


def mutare_calculator():
    global stare, ultima
    ultima = alfabeta.minimax_alfa_beta(stare, int(adancime.get()))
    stare = joc.stare_succesoare(stare, ultima)
    deseneaza()


def deseneaza():
    panza.delete("all")
    final = joc.este_terminala(stare)
    permise = set() if final else {m for m, c in joc.actiuni(stare)}

    for m in range(9):
        x, y = (m % 3) * 3 * L, (m // 3) * 3 * L
        rezultat = stare["mari"][m]
        fundal = "permis" if m in permise else rezultat
        if fundal in FUNDAL:
            panza.create_rectangle(x, y, x + 3 * L, y + 3 * L, fill=FUNDAL[fundal], width=0)
        if rezultat in CULORI:   # tabla mica castigata
            panza.create_text(x + 1.5 * L, y + 1.5 * L, text=rezultat,
                              font=("Segoe UI", 100, "bold"), fill=CULORI[rezultat])
            continue

        for c in range(9):
            simbol = stare["tabla"][m * 9 + c]
            cx, cy = x + (c % 3) * L + L // 2, y + (c // 3) * L + L // 2
            if (m, c) == ultima:
                panza.create_rectangle(cx - L // 2 + 4, cy - L // 2 + 4, cx + L // 2 - 4, cy + L // 2 - 4,
                                       outline=CULORI[joc.calculator], width=2)
            if simbol:
                panza.create_text(cx, cy, text=simbol, font=("Segoe UI", 20, "bold"), fill=CULORI[simbol])

    for i in range(1, 9):
        grosime, culoare = (4, "#333") if i % 3 == 0 else (1, "#bbb")
        panza.create_line(i * L, 0, i * L, 9 * L, width=grosime, fill=culoare)
        panza.create_line(0, i * L, 9 * L, i * L, width=grosime, fill=culoare)

    c = joc.castigator(stare)
    if c == joc.om:
        mesaj.config(text="Ai câștigat!")
    elif c == joc.calculator:
        mesaj.config(text="Calculatorul a câștigat.")
    elif final:
        mesaj.config(text="Remiză.")
    elif stare["jucator"] == joc.om:
        mesaj.config(text="Rândul tău (X)")
    else:
        mesaj.config(text="Calculatorul gândește...")


fereastra = tk.Tk()
fereastra.title("X și 0 Ultimate")
fereastra.resizable(False, False)

bara = tk.Frame(fereastra, pady=8)
bara.pack()
tk.Label(bara, text="Adâncime").pack(side="left")
adancime = tk.Spinbox(bara, from_=1, to=6, width=3, justify="center")
adancime.delete(0, "end")
adancime.insert(0, "4")
adancime.pack(side="left", padx=(4, 16))
tk.Label(bara, text="Începe").pack(side="left")
incepe = tk.StringVar(value="Om")
tk.OptionMenu(bara, incepe, "Om", "Calculator").pack(side="left", padx=(4, 16))
tk.Button(bara, text="Joc nou", command=joc_nou).pack(side="left")

panza = tk.Canvas(fereastra, width=9 * L, height=9 * L, bg="white", highlightthickness=0)
panza.pack(padx=12)
panza.bind("<Button-1>", click)

mesaj = tk.Label(fereastra, font=("Segoe UI", 12), pady=8)
mesaj.pack()

joc_nou()
fereastra.mainloop()
