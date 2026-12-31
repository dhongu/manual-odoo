# Subvenții: cererea de rambursare și finalizarea

Acest articol continuă [Subvenții și fonduri nerambursabile](subventii-si-fonduri-nerambursabile.md). Acolo creați contractul, înregistrați tranșele și recunoașteți venitul. Ecranele apar numai dacă funcția pentru granturi este instalată.

## 7. Depuneți cererea de rambursare

- Pe contract, apăsați **Cerere de rambursare**.
- Verificați **Perioadă de la** și **Perioadă până la**, apoi apăsați **Generează liniile**.
- Verificați **Sumă solicitată la rambursare**: este totalul eligibil net înmulțit cu procentul nerambursabil.
- Apăsați **Depune**.

![Cererea cu perioada, butonul Generează liniile și suma solicitată de 24.250 lei](images/sub_06_cerere.png)

Butonul din coloana **Linii** deschide facturile din fiecare categorie.

- Pentru dosar, apăsați **Tipărește PDF** sau **Exportă Excel**.
- După răspunsul finanțatorului, apăsați **Aprobă** sau **Respinge**.

![Cererea depusă, cu butoanele Aprobă, Tipărește PDF și Exportă Excel](images/sub_07_cerere_depusa.png)

Cererea nu face note contabile. Stabiliți cu contabilul dacă înregistrează acum creanța din subvenție. Când banii intră, înregistrați o tranșă (pasul 4 din articolul principal), apoi apăsați **Marchează rambursată**.

## 8. Faceți cererea următoare

- Apăsați din nou **Cerere de rambursare**.
- Odoo propune perioada după ultima cerere nerespinsă.

Facturile dintr-o cerere depusă, aprobată sau rambursată nu mai intră în altă cerere. Facturile unei cereri respinse pot fi cerute din nou. Dacă nu există facturi noi, cererea rămâne fără linii.

## 9. Finalizați contractul

- Verificați **Rămas amânat (475/131)**.
- Apăsați **Finalizează**.

Butonul nu verifică soldul amânat. La active, continuați recunoașterea pe măsura amortizării. La cheltuieli, recunoașteți numai venitul pentru cheltuielile efectuate și acceptate. Suma necuvenită nu este venit; contabilul o înregistrează ca sumă de restituit.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Contractul este reziliat. | Apăsați **Anulează**. Nu se poate anula un contract finalizat. Odoo nu stornează notele; cereți contabilului să verifice sumele de restituit. |
| Doriți să readuceți un contract anulat în ciornă. | **Resetează** funcționează doar fără tranșe contabilizate. |
| **Depune** afișează că liniile sunt în altă cerere. | Apăsați **Generează liniile**, apoi **Depune**. |

**Proces:** CB036
