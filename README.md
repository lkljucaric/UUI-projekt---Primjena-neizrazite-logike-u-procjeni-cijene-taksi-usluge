# README - PRIMJENA NEIZRAZITE LOGIKE U PROCJENI CIJENE TAKSI USLUGE

## Opis projekta
Ova aplikacija predstavlja projektni zadatak iz kolegija Uvod u umjetnu inteligenciju.
Aplikacija koristi neizrazitu logiku (eng. fuzzy logic) za procjenu cijene taksi usluge na temelju više ulaznih parametara, kao što su doba dana, tip dana, vremenski uvjeti, udaljenost vožnje, broj putnika i tip vozila. Program je implementiran u programskom jeziku Python i izvodi se kao konzolna aplikacija.

## Potrebne biblioteke
Za pokretanje aplikacije potrebno je imati instaliran paketni upravitelj pip

Aplikacija koristi sljedeće Python biblioteke:
- numpy
- scikit-fuzzy
- matplotlib

Biblioteke se mogu instalirati pomoću naredbi:
pip install numpy scikit-fuzzy matplotlib

Ako naredba pip nije prepoznata, može se koristiti:
python -m pip install numpy scikit-fuzzy matplotlib

## Pokretanje aplikacije
U terminalu/Command Promptu pozicionirajte se u direktorij s datotekom main.py te pokrenite aplikaciju naredbom python main.py.
Slijedite upute u terminalu za unos parametara vožnje.
Nakon izračuna, aplikacija će ispisati:
- tip vozila
- početnu tarifu vozila
- cijenu po kilometru
- izračunati multiplikator
- procijenjenu cijenu vožnje
- 
Opcionalno je moguće prikazati i grafičke prikaze neizrazitih skupova i rezultata.

