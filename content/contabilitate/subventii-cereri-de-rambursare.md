# Subvenții: cererea de rambursare și finalizarea

Acest articol continuă [Subvenții și fonduri nerambursabile](subventii-si-fonduri-nerambursabile.md). Acolo creați contractul, înregistrați tranșele și recunoașteți venitul. Ecranele apar numai dacă funcția pentru granturi este instalată.

## 7. Depuneți cererea de rambursare

- Pe contract, apăsați **Cerere de rambursare**. Odoo creează cererea și liniile ei.
- Verificați **Perioadă de la** ① și **Perioadă până la** ②.
- Dacă schimbați perioada, apăsați **Generează liniile** ③.
- Verificați categoriile ④. Butonul din coloana **Linii** deschide facturile din fiecare categorie.
- Verificați **Sumă solicitată la rambursare** ⑤.
- Apăsați **Depune** ⑥.

![Cererea cu perioada, liniile și suma solicitată de 24.250 lei](images/sbc_01_cerere.png)

Suma solicitată este totalul eligibil net înmulțit cu procentul nerambursabil. În exemplu: 48.500 lei × 50% = 24.250 lei.

- Pentru dosar, apăsați **Tipărește PDF** ① sau **Exportă Excel** ②.
- După răspunsul finanțatorului, apăsați **Aprobă** ③ sau **Respinge** ④.

![Cererea depusă, cu butoanele Aprobă, Respinge, Tipărește PDF și Exportă Excel](images/sbc_02_depusa.png)

La depunere, Odoo completează **Data depunerii** ⑤ cu data curentă.

Cererea nu face note contabile. După aprobare, înregistrați pe contract o tranșă, cu data aprobării (pasul 4 din articolul principal). Treceți numai suma care nu este deja într-o altă tranșă. Verificați suma înainte de contabilizare.

- După ce banii intră în bancă, apăsați **Marchează rambursată** pe cerere.

## 8. Faceți cererea următoare

- Apăsați din nou **Cerere de rambursare** pe contract.
- Verificați perioada. Odoo propune ziua de după ultima cerere nerespinsă.

Facturile dintr-o cerere depusă, aprobată sau rambursată nu mai intră în altă cerere. Facturile unei cereri respinse pot fi cerute din nou. Dacă nu există facturi noi, cererea rămâne fără linii și nu se poate depune.

## 9. Finalizați contractul

- Verificați **Venituri amânate rămase**.
- Apăsați **Finalizează**.

La o subvenție pentru cheltuieli sau dobânzi, Odoo oprește finalizarea cât timp mai sunt venituri amânate. Recunoașteți numai venitul pentru cheltuielile efectuate și acceptate. Nu recunoașteți venit doar pentru a finaliza contractul.

Suma necuvenită se restituie. Înregistrați-o manual: 472100 = 462, iar la active 475120 = 462.

:::{important}
Odoo nu scade nota manuală din **Venituri amânate rămase**. La cheltuieli sau dobânzi, contractul rămâne **În derulare**.
:::

La o subvenție pentru active, finalizarea este permisă și cu venituri amânate. Continuați recunoașterea pe măsura amortizării.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați depus cererea cu o greșeală. | Apăsați **Resetează la ciornă**, corectați și depuneți din nou. |
| Contractul este reziliat. | Înregistrați întâi corecturile și sumele de restituit (472100 = 462 sau 475120 = 462). Apoi apăsați **Anulează**. Odoo nu stornează notele. |
| Doriți să readuceți un contract anulat în ciornă. | **Resetează** funcționează doar fără tranșe contabilizate. |
| **Depune** afișează că liniile sunt în altă cerere. | Apăsați **Generează liniile**, apoi **Depune**. |

**Proces:** CB036
