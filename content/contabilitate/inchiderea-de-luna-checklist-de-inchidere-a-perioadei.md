# Închiderea de lună – checklist de închidere a perioadei

Închiderea lunii adună într-un singur ecran verificările pe care le faceți înainte de a declara luna încheiată. Odoo recalculează o parte din ele din contabilitate. Celelalte le confirmați manual.

Ecranul apare numai dacă funcția de închidere a perioadei este instalată.

## Înainte de a începe

- Ați postat documentele lunii.
- Ați reconciliat extrasele bancare.
- Ați postat repartizările (471/472).
- Ați postat impozitul (691, 697 sau 698), la sfârșit de trimestru sau de an.
- Ați închis apoi veniturile și cheltuielile pe 121.

## 1. Configurați conturile de control

Faceți acest pas o singură dată.

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Conturi de control pentru închiderea periodică (RO)**.
- Verificați prefixele de cont și ajustați-le la planul dumneavoastră de conturi.

![Conturile de control din Setări, grupate pe casă și TVA, imobilizări, furnizori și solduri închise](images/inl_01_conturi_control.png)

Un prefix gol scoate verificarea din checklist. Dacă închideți 121 doar anual, goliți **Conturi de cheltuieli și venituri**.

## 2. Creați checklist-ul lunii

- Deschideți **Contabilitate → Contabilitate → Închidere → Închidere Perioadă (RO)**.
- Apăsați **Nou(ă)**.
- La **Tip declarație**, alegeți **RO – Checklist Închidere Perioadă** și completați **Date** cu luna care se închide.
- Apăsați **Generează declarație**.

![Fereastra de creare, cu tipul checklist, datele lunii și butonul Generează declarație](images/inl_02_checklist_nou.png)

:::{note}
Fereastra propune luna precedentă. Verificați datele.
:::

## 3. Citiți verificările

Pentru a redeschide fișa, apăsați bara **Verificări** de pe cardul lunii.

Confirmările manuale sunt grupate pe cicluri. Verificările calculate de Odoo sunt la sfârșitul listei, fără titlu de grup. Fiecare are un rezultat în dreapta.

| Rezultat | Ce înseamnă |
|---|---|
| **Revizuit** | Verificarea a trecut sau a fost confirmată. |
| **Anomalie** | S-a găsit o diferență. |
| **De revizuit** | Confirmare manuală sau declarație care încă are termen. |

![Fișa lunii, cu o verificare revizuită și o anomalie pe conturile de cheltuieli și venituri](images/inl_03_verificari.png)

## 4. Rezolvați anomaliile

- Apăsați titlul verificării. Odoo deschide înregistrările care au produs anomalia.
- Corectați în ecranul lor: postați, reconciliați sau generați nota.
- Reveniți în fișa lunii și verificați rezultatul.

![Liniile contabile din spatele verificării, cu cheltuielile din noiembrie neînchise pe 121](images/inl_04_linii_verificare.png)

În exemplu, închiderea lunii noiembrie nu era făcută. După închiderea ei, verificarea a devenit **Revizuit**.

## 5. Confirmați manual

Pentru confirmările manuale, după ce ați făcut controlul:

- Apăsați rezultatul verificării.
- Alegeți **Revizuit**.

![Lista de rezultate a unei verificări, cu opțiunea Revizuit](images/inl_05_marcare_rezultat.png)

:::{important}
Puteți marca **Revizuit** și o anomalie. Marcați numai dacă ați verificat cauza și ați notat explicația.
:::

Butonul **Validează** apare numai când toate verificările sunt **Revizuit**.

Continuarea este în articolul [Situații lunare, validare și blocarea perioadei](situatii-lunare-validare-si-blocarea-perioadei.md).

## Ce verifică checklist-ul

| Grup | Exemple |
|---|---|
| Confruntări de sume | Casa (531), jurnalele de TVA (4426/4427), amortizarea, imobilizările, balanța. |
| Solduri închise | Viramente interne (581), conturile de clasă 6 și 7, repartizările 471/472. |
| Operațiuni neterminate | Documente în ciornă, e-Factura, avansuri, recepții fără factură, stoc negativ. |
| Declarații | D300 și alte declarații, în funcție de funcțiile instalate. |
| Confirmări manuale | Casa numărată, inventarul, soldurile de parteneri. |

Câte verificări vedeți depinde de funcțiile instalate. O declarație nedepusă rămâne **De revizuit** până la termen, apoi devine **Anomalie**.

:::{important}
Verificarea **Jurnale TVA față de contabilitate** arată anomalie și când TVA este corect. Se întâmplă la taxare inversă și după nota de închidere a TVA. Comparați jurnalele de TVA cu D300, apoi marcați **Revizuit**.
:::

:::{important}
Pentru luna noiembrie, D300 și D112 au termen 21 decembrie, nu 25. Checklist-ul poate arăta încă **De revizuit** după acest termen.
:::

:::{warning}
În anul nou, balanța nu arată soldul inițial al conturilor 28x și 29x. Verificați soldul lor în registrul imobilizărilor.
:::

**Procese:** CB013, CB047
