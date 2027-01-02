# Planul de încărcare al cursei

Planul de încărcare arată unde stă fiecare cărucior sau palet în camion. Regula este simplă: **ultima oprire se încarcă prima**, în față. Astfel, șoferul găsește lângă ușă marfa primului client.

## Înainte de a începe

- Cursa are vehicul și ordinea opririlor este stabilită. Vedeți [Ruta și harta cursei](ruta-si-harta-cursei.md).
- Pentru a muta cărucioarele în plan aveți nevoie de rolul **Planificator**. Planul se poate citi și tipări fără acest rol.
- Ați configurat vehiculul și tipul de cărucior sau palet, cu pașii 1 și 2 de mai jos. Îi faceți o singură dată.

## 1. Completați dimensiunile vehiculului

- În aplicația **Flotă**, deschideți vehiculul, apoi pagina **Model**.
- În grupul **Plan de încărcare**, selectați **Tip de spațiu de încărcare**. Odoo completează dimensiunile uzuale.
- Măsurați vehiculul și corectați **Lungime de încărcare (m)** și **Lățime de încărcare (m)**. La dubiță, măsurați lățimea dintre pasajele roților.
- Verificați **Descărcare**: **Ușa din spate**, **Ușa din spate și ușa laterală dreapta** sau **Orice parte**.

![Vehiculul, pagina Model, grupul Plan de încărcare cu tipul și dimensiunile](images/plan_01_vehicul_dimensiuni.png)

Dacă vehiculul are ușă laterală, completați și **Distanța din față la ușa laterală (m)**. Ea diferă de la un model la altul.

Dacă nu știți dimensiunile, lăsați-le necompletate și completați **Rânduri de încărcare** și **Coloane de încărcare**.

## 2. Alegeți tipul obișnuit de cărucior sau palet

- Deschideți **Inventar → Configurare → Setări**, secțiunea **Operații**.
- La **Plan de încărcare**, selectați tipul folosit cel mai des, apoi apăsați **Salvează**.

![Setarea Plan de încărcare, cu tipul Europallet și legătura Tipuri de pachete](images/plan_09_tip_implicit.png)

Cursele noi pornesc cu acest tip. Pentru alt tip, apăsați **Tipuri de pachete** și completați lungimea și lățimea.

## 3. Completați numărul de cărucioare sau paleți

- Deschideți livrarea, apoi pagina **Informații suplimentare**.
- Completați **Cărucioare / paleți**, în grupul **Cursă**.

![Livrarea, pagina Informații suplimentare, cu câmpul Cărucioare / paleți](images/plan_02_numar_pe_livrare.png)

Dacă livrările sunt într-un lot, puteți completa numărul direct pe lot. Numărul de pe lot le înlocuiește pe cele de pe livrări.

:::{tip}
În **Livrări nealocate**, bifați mai multe rânduri și completați numărul o singură dată, pentru toate.
:::

După validarea livrării, Odoo înlocuiește cifra cu numărul real al cărucioarelor care au număr de serie. Dacă livrarea nu are astfel de cărucioare, rămâne cifra dumneavoastră.

## 4. Citiți planul

- Deschideți cursa, apoi pagina **Plan de încărcare**.
- Verificați **Tip de cărucior / palet**.
- Dacă paleții stau cu latura lungă de-a latul, bifați **Latura lungă de-a latul camionului** și salvați.

![Planul de încărcare, cu tipul de palet și poziția 1 încadrate](images/plan_03_plan_carucioare.png)

Camionul este văzut de sus, cu fața în stânga și ușa din spate în dreapta. Poziția 1 este în față, pe stânga. Cercul închis la culoare are numărul opririi.

Dacă vehiculul nu are dimensiuni, fața camionului este sus, iar desenul nu este la scară.

## 5. Mutați un cărucior sau un palet

- Trageți-l pe altă poziție. Pe un ecran tactil, apăsați pe el, apoi pe poziția nouă.

Dacă poziția este ocupată, cele două își schimbă locurile. Un ac arată ce ați mutat manual. Aceste cărucioare rămân pe loc când Odoo recalculează planul.

![Plan modificat manual, cu avertizările și butonul Rearanjează încadrate](images/plan_04_plan_modificat.png)

:::{warning}
**Rearanjează** șterge toate mutările manuale și așază din nou marfa după ordinea opririlor. Butonul cere confirmare.
:::

## 6. Verificați avertizările

| Avertizare | Ce faceți |
|---|---|
| „Cărucioare sau paleți fără loc în camion” | Alegeți un vehicul mai mare sau mutați o livrare. Ce nu încape apare sub camion, la **Fără loc**. |
| „… marfa ei nu poate fi scoasă. În drum stă marfa pentru oprirea ….” | Mutați marfa mai aproape de ușă sau acceptați reașezarea la client. |
| „Tipul acesta de cărucior sau palet nu încape în vehicul.” | Alegeți alt tip, altă direcție sau alt vehicul. |

Avertizările nu opresc plecarea. Odoo nu verifică greutatea pe osie, înălțimea, stivuirea sau ancorarea mărfii.

## 7. Tipăriți fișa de încărcare

- Apăsați **Tipărește fișa de încărcare**, în partea de sus a cursei.

![Cursa, cu butonul Tipărește fișa de încărcare încadrat](images/plan_08_tipareste_fisa.png)

Fișa are planul, avertizările și tabelul **Ordinea încărcării**. Primul rând din tabel este ultima oprire.

![Fișa de încărcare tipărită, cu planul și tabelul Ordinea încărcării](images/plan_07_fisa_incarcare.png)

Pentru mai multe camioane, bifați cursele în listă și selectați **Tipăriți → Fișă de încărcare**. Fiecare cursă are pagina ei.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| Butonul de tipărire lipsește | Completați **Cărucioare / paleți** pe livrări sau pe lot. |
| „Planul are nevoie de un vehicul cu dimensiuni și de un tip de cărucior sau palet cu lungime și lățime.” | Selectați vehiculul și tipul sau completați dimensiunile lor. |
| „Numărul de cărucioare sau paleți trebuie să fie între 0 și 500.” | Corectați numărul. |
| „Camionul poate avea cel mult 30 rânduri și 6 coloane.” | Micșorați numărul de rânduri sau de coloane. |
| „Planul de încărcare s-a schimbat. Deschideți din nou cursa.” | Alt utilizator a modificat cursa. Reîncărcați pagina și repetați mutarea. |
| „Planul de încărcare pentru … nu se mai poate schimba.” | Cursa a plecat. Fișa se poate tipări în continuare. |
| Ordinea opririlor s-a schimbat după tipărire | Tipăriți din nou fișa și înlocuiți-o pe cea veche. |

Urmează [Încărcarea și plecarea cursei](incarcarea-si-plecarea.md).

**Proces:** DS005
