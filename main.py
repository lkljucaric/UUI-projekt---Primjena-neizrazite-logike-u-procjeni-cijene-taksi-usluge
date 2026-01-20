import numpy as np
import skfuzzy as fuzzy
from skfuzzy import control as ctrl

class FuzzyTaksi:
    def __init__(self):
        self.doba = ctrl.Antecedent(np.arange(0, 25, 1), "doba_dana")
        self.tip_dana = ctrl.Antecedent(np.arange(0, 2.01, 0.01), "tip_dana")
        self.vrijeme = ctrl.Antecedent(np.arange(0, 10.1, 0.1), "vrijeme")
        self.udaljenost = ctrl.Antecedent(np.arange(0, 25.1, 0.1), "udaljenost_km")
        self.putnici = ctrl.Antecedent(np.arange(1, 5.01, 0.01), "putnici")
        self.multiplikator = ctrl.Consequent(np.arange(1.0, 2.01, 0.01), "multiplikator")

        # Doba dana
        self.doba["rano_jutro"] = fuzzy.trapmf(self.doba.universe, [4, 5, 6, 7])
        self.doba["jutro"] = fuzzy.trapmf(self.doba.universe, [6, 7.5, 9, 10])
        self.doba["dan"] = fuzzy.trapmf(self.doba.universe, [9, 11, 15, 17])
        self.doba["vecer"] = fuzzy.trapmf(self.doba.universe, [16, 18, 20, 22])
        self.doba["noc"] = fuzzy.trapmf(self.doba.universe, [21, 23, 24, 24])

        # Tip dana - 0 radni, 1 vikend, 2 blagdan
        self.tip_dana["radni"] = fuzzy.trimf(self.tip_dana.universe, [0, 0, 1])
        self.tip_dana["vikend"] = fuzzy.trimf(self.tip_dana.universe, [0, 1, 2])
        self.tip_dana["blagdan"] = fuzzy.trimf(self.tip_dana.universe, [1, 2, 2])

        # Vrijeme - vremenske (ne)prilike
        self.vrijeme["idealno"] = fuzzy.trapmf(self.vrijeme.universe, [0, 0, 1.5, 3])
        self.vrijeme["promjenjivo"] = fuzzy.trapmf(self.vrijeme.universe, [2, 3.5, 5, 6.5])
        self.vrijeme["lose"] = fuzzy.trapmf(self.vrijeme.universe, [5.5, 7, 8.5, 9.5])
        self.vrijeme["ekstremni_uvjeti"] = fuzzy.trapmf(self.vrijeme.universe, [8.5, 9.5, 10, 10])

        # Udaljenost/kilometraža vožnje
        self.udaljenost["kratko"] = fuzzy.trapmf(self.udaljenost.universe, [0, 0, 2, 4])
        self.udaljenost["srednje"] = fuzzy.trapmf(self.udaljenost.universe, [3, 5, 7, 9])
        self.udaljenost["dugo"] = fuzzy.trapmf(self.udaljenost.universe, [8, 11, 14, 17])
        self.udaljenost["vrlo_dugo"] = fuzzy.trapmf(self.udaljenost.universe, [15, 18, 22, 25])

        # Putnici
        self.putnici["solo"] = fuzzy.trimf(self.putnici.universe, [1, 1, 1.5])
        self.putnici["par"] = fuzzy.trimf(self.putnici.universe, [1.5, 2, 2.5])
        self.putnici["grupa"] = fuzzy.trimf(self.putnici.universe, [2.5, 3, 3.5])
        self.putnici["puno"] = fuzzy.trimf(self.putnici.universe, [3.5, 4, 5])

        # Multiplikator cijene
        self.multiplikator["vrlo_nizak"] = fuzzy.trimf(self.multiplikator.universe, [1.0, 1.0, 1.1])
        self.multiplikator["nizak"] = fuzzy.trimf(self.multiplikator.universe, [1.05, 1.15, 1.3])
        self.multiplikator["srednji"] = fuzzy.trimf(self.multiplikator.universe, [1.25, 1.4, 1.5])
        self.multiplikator["visok"] = fuzzy.trimf(self.multiplikator.universe, [1.45, 1.6, 1.8])
        self.multiplikator["vrlo_visok"] = fuzzy.trimf(self.multiplikator.universe, [1.7, 1.9, 2.0])

        # Pravila neizrazite logike
        pravila_opcenito = [
            # 1) Doba dana
            ctrl.Rule(self.doba["rano_jutro"], self.multiplikator["srednji"]),
            ctrl.Rule(self.doba["jutro"], self.multiplikator["vrlo_nizak"]),
            ctrl.Rule(self.doba["dan"], self.multiplikator["nizak"]),
            ctrl.Rule(self.doba["vecer"], self.multiplikator["srednji"]),
            ctrl.Rule(self.doba["noc"], self.multiplikator["visok"]),

            # 2) Tip dana
            ctrl.Rule(self.tip_dana["radni"], self.multiplikator["nizak"]),
            ctrl.Rule(self.tip_dana["vikend"], self.multiplikator["srednji"]),
            ctrl.Rule(self.tip_dana["blagdan"], self.multiplikator["visok"]),

            # 3) Vremenski uvjeti
            ctrl.Rule(self.vrijeme["idealno"], self.multiplikator["vrlo_nizak"]),
            ctrl.Rule(self.vrijeme["promjenjivo"], self.multiplikator["srednji"]),
            ctrl.Rule(self.vrijeme["lose"], self.multiplikator["visok"]),
            ctrl.Rule(self.vrijeme["ekstremni_uvjeti"], self.multiplikator["vrlo_visok"]),

            # 4) Udaljenost
            ctrl.Rule(self.udaljenost["kratko"], self.multiplikator["vrlo_nizak"]),
            ctrl.Rule(self.udaljenost["srednje"], self.multiplikator["srednji"]),
            ctrl.Rule(self.udaljenost["dugo"], self.multiplikator["visok"]),
            ctrl.Rule(self.udaljenost["vrlo_dugo"], self.multiplikator["vrlo_visok"]),

            # 5) Putnici
            ctrl.Rule(self.putnici["solo"], self.multiplikator["vrlo_nizak"]),
            ctrl.Rule(self.putnici["par"], self.multiplikator["nizak"]),
            ctrl.Rule(self.putnici["grupa"], self.multiplikator["srednji"]),
            ctrl.Rule(self.putnici["puno"], self.multiplikator["visok"]),
        ]

        pravila_kombinacije = [
            ctrl.Rule(self.doba["noc"] & self.vrijeme["lose"], self.multiplikator["vrlo_visok"]),
            ctrl.Rule(self.doba["noc"] & self.vrijeme["ekstremni_uvjeti"], self.multiplikator["vrlo_visok"]),
            ctrl.Rule(self.tip_dana["blagdan"] & (self.doba["vecer"] | self.doba["noc"]), self.multiplikator["vrlo_visok"]),
            ctrl.Rule(self.udaljenost["vrlo_dugo"] & self.vrijeme["lose"], self.multiplikator["vrlo_visok"]),
            ctrl.Rule(self.putnici["puno"] & self.doba["noc"], self.multiplikator["vrlo_visok"]),
            ctrl.Rule(self.doba["jutro"] & self.vrijeme["idealno"] & self.tip_dana["radni"], self.multiplikator["vrlo_nizak"]),
        ]

        sustav = ctrl.ControlSystem(pravila_opcenito + pravila_kombinacije)
        self.sim = ctrl.ControlSystemSimulation(sustav)

        # Tarife po tipu vozila (izvan fuzzy sustava)
        self.tarife = {
            "standard": {"start": 2.0, "km": 1.2},
            "premium": {"start": 3.0, "km": 1.5},
            "kombi": {"start": 3.5, "km": 1.7},
        }

    def izracunaj_multiplikator(self, doba_dana, tip_dana, vrijeme, udaljenost_km, putnici):
        self.sim.input["doba_dana"] = float(doba_dana)
        self.sim.input["tip_dana"] = float(tip_dana)
        self.sim.input["vrijeme"] = float(vrijeme)
        self.sim.input["udaljenost_km"] = float(udaljenost_km)
        self.sim.input["putnici"] = float(putnici)

        self.sim.compute()
        return float(self.sim.output["multiplikator"])

    def izracunaj_cijenu(self, doba_dana, tip_dana, vrijeme, udaljenost_km, putnici, tip_vozila):
        if tip_vozila not in self.tarife:
            raise ValueError("Nepoznat tip vozila. Koristi: standard/premium/kombi.")

        tarifa = self.tarife[tip_vozila]
        mult = self.izracunaj_multiplikator(doba_dana, tip_dana, vrijeme, udaljenost_km, putnici)

        osnovno = tarifa["start"] + tarifa["km"] * float(udaljenost_km)
        ukupno = osnovno * mult
        return ukupno, mult
    
    def prikazi_skupove(self): self.doba.view(), self.tip_dana.view(), self.vrijeme.view(), self.udaljenost.view(), self.putnici.view(), self.multiplikator.view()

    def prikazi_rezultat(self):
        self.multiplikator.view(sim=self.sim)


def ucitaj_float(prompt, minV=None, maxV=None):
    while True:
        try:
            x = float(input(prompt).strip().replace(",", "."))
            if minV is not None and x < minV:
                print(f"Vrijednost mora biti >= {minV}.")
                continue
            if maxV is not None and x > maxV:
                print(f"Vrijednost mora biti <= {maxV}.")
                continue
            return x
        except ValueError:
            print("Unos nije valjan broj. Pokušaj ponovno.")


def ucitaj_int(prompt, minV=None, maxV=None):
    while True:
        try:
            x = int(input(prompt).strip())
            if minV is not None and x < minV:
                print(f"Vrijednost mora biti >= {minV}.")
                continue
            if maxV is not None and x > maxV:
                print(f"Vrijednost mora biti <= {maxV}.")
                continue
            return x
        except ValueError:
            print("Unos nije valjan cijeli broj. Pokušaj ponovno.")


def ucitaj_tip_dana():
    print("\nTip dana:")
    print("  0 - radni dan")
    print("  1 - vikend")
    print("  2 - blagdan")
    return ucitaj_int("Odaberi tip dana (0/1/2): ", 0, 2)


def ucitaj_tip_vozila():
    print("\nTip vozila:")
    print("  1 - standard")
    print("  2 - premium")
    print("  3 - kombi")
    izbor = ucitaj_int("Odaberi tip vozila (1/2/3): ", 1, 3)
    if izbor == 1:
        return "standard"
    if izbor == 2:
        return "premium"
    return "kombi"


def pokreni_FuzzyTaksi():
    ft = FuzzyTaksi()
    print("=== Fuzzy Taksi: izracun cijene taksi usluge ===")

    while True:
        print("\n== Unesite parametre voznje ==")

        while True:
            doba_dana = ucitaj_int("Doba dana (0-24): ")
            if 0 <= doba_dana <= 24:
                break
            print("Greška: Doba dana mora biti između 0 i 24.")

        while True:
            tip_dana = ucitaj_tip_dana()
            if tip_dana in (0, 1, 2):
                break
            print("Greška: Neispravan tip dana.")

        while True:
            vrijeme = ucitaj_float("Vremenski uvjeti (idealno-0, ekstremno-10): ")
            if 0 <= vrijeme <= 10:
                break
            print("Greška: Vremenski uvjeti moraju biti opisani brojem u rasponu od 0 do 10.")

        while True:
            udaljenost_km = ucitaj_float("Udaljenost (0-25 km): ")
            if 0 <= udaljenost_km <= 25:
                break
            print("Greška: Udaljenost mora biti u rasponu od 0 do 25 km.")

        while True:
            putnici = ucitaj_int("Broj putnika (1-5): ")
            if 1 <= putnici <= 5:
                break
            print("Greška: Broj putnika mora biti u rasponu od 1 do 5.")

        while True:
            tip_vozila = ucitaj_tip_vozila()
            if tip_vozila in ("standard", "premium", "kombi"):
                break
            print("Greška: nepoznat tip vozila.")

        cijena, mult = ft.izracunaj_cijenu(doba_dana, tip_dana, vrijeme, udaljenost_km, putnici, tip_vozila)
        tarifa = ft.tarife[tip_vozila]

        print("\n=== REZULTAT ===")
        print(f"Tip vozila: {tip_vozila}")
        print(f"Startna tarifa: {tarifa['start']:.2f} EUR")
        print(f"Cijena po km: {tarifa['km']:.2f} EUR/km")
        print(f"Multiplikator: {mult:.2f}")
        print(f"Procijenjena cijena: {cijena:.2f} EUR")

        graf = input("\nPrikaz grafova? (1=skupovi, 2=rezultat, 3=oba, enter=preskoci): ").strip()

        if graf == "1":
            ft.prikazi_skupove()
        elif graf == "2":
            ft.prikazi_rezultat()
        elif graf == "3":
            ft.prikazi_skupove()
            ft.prikazi_rezultat()

        opet = input("\nZelite novu procjenu? (da/ne): ").strip().lower()
        if opet not in ("da", "d", "Da", "DA", "yes", "y"):
            print("\n=== Hvala Vam sto ste koristili Fuzzy Taksi! ===")
            break

if __name__ == "__main__":
    pokreni_FuzzyTaksi()