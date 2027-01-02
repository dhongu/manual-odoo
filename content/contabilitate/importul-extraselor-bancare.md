# Importul extraselor bancare

Importul aduce în Odoo tranzacțiile din fișierul descărcat de la bancă, cu data, suma, descrierea și soldurile. Nu mai copiați extrasul linie cu linie, iar reconcilierea pornește de la liniile deja introduse.

Faceți importul ori de câte ori aveți un extras nou, de preferat zilnic, și obligatoriu înainte de închiderea lunii. Fiecare linie importată intră în contabilitate pe contul de suspensie al jurnalului (512500) până o reconciliați. La închiderea lunii, nu lăsați acolo tranzacții din extras; sumele neclare se trec în contul 473.

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră. În unele baze, ca în imagini, aplicația **Contabilitate** se numește **Facturare**.

## Înainte de a începe

- Aveți câte un [jurnal de bancă](jurnale-contabile.md) pentru fiecare cont, cu IBAN-ul firmei.
- Partenerii au completat codul fiscal, pentru ca Odoo să îi poată recunoaște.
- Pentru butonul **Import (OCA)** aveți dreptul de contabil: **Afișați toate funcțiile din contabilitate**.

## 1. Alegeți fișierul și calea de import

| Banca sau fișierul | Ce descărcați din internet banking | Cum importați | Ce verificați pe jurnal |
|---|---|---|---|
| Banca Transilvania | Extras MT940 | **Import (OCA)** | **BIC/SWIFT** exact `BTRLRO22` |
| CEC Bank | Extras MT940 | **Import (OCA)** | **BIC/SWIFT** exact `CECEROBU` |
| Revolut Business | Export MT940, cu toate monedele într-un fișier | **Import (OCA)** | **BIC/SWIFT** care începe cu `REVO`; câte un jurnal pentru fiecare monedă, cu același IBAN |
| ING Business | CSV „Istoric conturi”, nemodificat | **Încărcare** | IBAN-ul din fișier |
| Altă bancă, în Excel sau CSV | XLSX sau CSV | **Încărcare**, cu potrivirea coloanelor | **Feed-uri bancare** pe **Manual** |
| Fișier CAMT.053 sau OFX | Formatul respectiv | **Încărcare** | **Feed-uri bancare** pe **Manual** |

Fișierele Excel, CSV și cele în valută sunt explicate în [Importul extraselor din Excel și CSV](importul-extraselor-excel-csv.md).

## 2. Configurați jurnalul

- Deschideți **Contabilitate → Configurare → Contabilitate → Jurnale** și alegeți jurnalul băncii.
- Pe pagina **Note contabile**, completați **Numar de cont bancar** ① cu IBAN-ul firmei.
- Completați **BIC/SWIFT** ② cu codul din tabel. Fără codul exact, fișierul MT940 nu este citit.
- La **Feed-uri bancare** ③, pentru MT940, alegeți **Import (OCA)**. Lista din paranteză arată formatele instalate.

![Jurnalul Banca Transilvania, cu IBAN-ul, codul BIC și opțiunea Import (OCA)](images/iex_01.png)

## 3. Importați fișierul MT940

- Deschideți **Contabilitate → Tablou de bord**.
- Pe cardul băncii, apăsați **Import (OCA)** ①.

![Cardul Banca Transilvania, cu butonul Import (OCA)](images/iex_02.png)

Porniți întotdeauna de pe cardul jurnalului. Astfel Odoo știe banca și poate citi varianta ei de MT940. Butonul **Încărcare** și opțiunea **Importă fișier** nu recunosc fișierele MT940.

- În fereastra **Import Bank Statement File**, alegeți fișierul ①.
- Apăsați **Import and View** ②.

![Fereastra de import, cu fișierul ales și butonul Import and View](images/iex_03.png)

Odoo creează un extras și afișează lista **Extrase bancă**. Fișierul rămâne atașat la extras.

## 4. Verificați soldurile

Deschideți lista din cardul băncii: **⋮ → Extrase**. Comparați **Sold inițial** și **Sold final** cu extrasul emis de bancă. În exemplu, extrasul din 15 decembrie pornește de la 50.000,00 lei. Are o încasare de 12.100,00 lei, o plată de 3.630,00 lei și un comision de 15,00 lei. Se încheie la 58.455,00 lei.

Un extras scris cu **roșu** nu se leagă. Fie soldul inițial plus tranzacțiile nu dau soldul final, fie soldul inițial diferă de soldul final al extrasului anterior. În exemplu, extrasul din 16 decembrie ① declară 59.500,00 lei.

![Lista Extrase bancă, cu extrasul din 16 decembrie scris cu roșu](images/iex_04.png)

- Deschideți extrasul. Mesajul ① spune ce sold se aștepta Odoo, aici 59.060,00 lei.
- Comparați cu extrasul băncii. Dacă banca arată 59.060,00 lei, corectați **Sold final** ②. Dacă arată 59.500,00 lei, lipsește o tranzacție de 440,00 lei: adăugați-o sau reimportați perioada completă.

![Extrasul cu mesajul Sold final incorect și soldul final 59.500,00 lei](images/iex_05.png)

Nu modificați soldul doar ca să dispară culoarea roșie.

## 5. Tranzacțiile importate deja

La fișierele MT940 și ING, fiecare tranzacție are o referință de la bancă. Dacă importați din nou același fișier, Odoo îl refuză ① și nu creează nimic.

![Mesajul care arată că fișierul a fost deja importat](images/iex_06.png)

Dacă noul fișier acoperă și zile importate, Odoo sare peste tranzacțiile cunoscute, le aduce numai pe cele noi și ajustează soldul inițial. Mesajul ① arată câte au fost ignorate.

![Mesajul că o tranzacție a fost ignorată, cu extrasul din 17 decembrie](images/iex_08.png)

:::{important}
La fișierele Excel și CSV obișnuite, Odoo **nu** recunoaște dublurile. Vedeți [Importul extraselor din Excel și CSV](importul-extraselor-excel-csv.md).
:::

## 6. Verificați partenerul

- Pe cardul băncii, apăsați **Tranzacții**. Se deschide **Potrivire bancă**.

La Banca Transilvania, Odoo leagă partenerul după codul fiscal scris în descriere (`C.I.F.:`). La CEC, îl leagă după codul fiscal din detaliile plății, dacă este scris la fel ca pe fișa partenerului, cu sau fără `RO`. La ING, folosește codul fiscal al contrapartidei din fișier.

- Verificați partenerul completat ①.
- La liniile fără partener, de exemplu comisioane și depuneri, apăsați **Setează partenerul** ② sau **Setează contul**.

![Ecranul Potrivire bancă, cu partenerul găsit după codul fiscal](images/iex_07.png)

Continuați cu [reconcilierea](reconcilieri-extrase-standard-odoo.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Lipsește butonul **Import (OCA)**. | Verificați **Feed-uri bancare** pe jurnal și dreptul de contabil al utilizatorului. |
| Odoo nu recunoaște fișierul MT940. | Porniți de pe cardul jurnalului și verificați **BIC/SWIFT**. |
| Fișierul este al altui cont sau al altei monede. | Importați în jurnalul cu IBAN-ul și moneda din fișier. |
| Un portofel Revolut lipsește. | Nu există jurnal cu acel IBAN și acea monedă. Creați-l și importați din nou. |
| Banca nu apare în tabel. | Descărcați extrasul în Excel, CSV, CAMT.053 sau OFX și folosiți **Încărcare**. |
| Extrasul conține salarii. | Vedeți [Plata salariilor în extrasele bancare](import-extrase-bancare.md). |

## Articole conexe

- [Importul extraselor din Excel și CSV](importul-extraselor-excel-csv.md)
- [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md)
- [Modele de reconciliere](modele-de-reconciliere.md)
- [Închiderea de lună](inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md)
