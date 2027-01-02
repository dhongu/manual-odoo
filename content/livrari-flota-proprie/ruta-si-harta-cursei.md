# Ruta și harta cursei

Acest articol descrie cum obțineți ordinea opririlor cu cei mai puțini kilometri, orele de sosire și traseul pe hartă. Ruta pleacă din depozit și se întoarce acolo.

## Înainte de a începe

- Cursa are livrări, vehicul și starea **În planificare** sau **Pregătită**. Vedeți [Planificarea curselor zilei](planificarea-curselor.md).
- Aveți rolul **Planificator**. Fără el, vedeți ruta, dar nu o puteți calcula sau schimba.
- Adresa depozitului are coordonate.
- Adresele cu program de recepție au intervalul de livrare completat.

## 1. Calculați ruta

- Deschideți **Inventar → Operații → Planificare curse → Curse**, apoi cursa.
- Verificați **Ora plecării**. Odoo o propune de pe vehicul, dar o puteți schimba.
- În pagina **Opriri**, apăsați **Calculează ruta**.

![Opririle ordonate, cu butoanele Calculează ruta și Actualizează orele și coloana Sosire încadrate](images/ruta_02_ruta_calculata.png)

Odoo ordonează opririle și completează coloana **Sosire**. Lângă butoane apar distanța, durata și ora întoarcerii la depozit.

Orele sunt în fusul orar al companiei. Semnul **(+1)** arată o sosire în ziua de după plecare.

:::{important}
Dacă ați marcat deja cursa pregătită, Odoo cere confirmarea. O ordine nouă schimbă și ordinea încărcării, deci anunțați depozitul.
:::

## 2. Verificați harta

- Deschideți pagina **Hartă**.
- Verificați că fiecare oprire este în localitatea corectă. Pătratul este depozitul.
- Pentru a vedea traseul pe telefon sau pe alt ecran, apăsați **Deschide în Google Maps**.

![Harta cursei, cu opririle numerotate și butonul Deschide în Google Maps încadrat](images/ruta_03_harta.png)

Odoo trimite către Google doar coordonatele, fără numele clienților. La peste 9 opriri apar mai multe linkuri, câte unul pentru fiecare parte a traseului.

## 3. Schimbați ordinea, dacă este nevoie

- Trageți oprirea pe noua poziție și salvați.
- Apăsați **Actualizează orele**.

Cele două butoane au efecte diferite:

- **Actualizează orele** păstrează ordinea dumneavoastră și recalculează doar orele și distanța;
- **Calculează ruta** ordonează din nou toate opririle.

![Ordinea schimbată manual, cu mesajul care cere actualizarea orelor](images/ruta_04_ordine_schimbata.png)

Mesajul albastru apare după orice schimbare care face orele inexacte: altă ordine, o livrare adăugată sau scoasă, altă oră de plecare, altă adresă sau alt interval. Odoo nu schimbă singur ordinea.

Dacă șoferul a primit deja cursa pe e-mail, apăsați **Trimite șoferului**, ca să primească ordinea nouă.

## 4. Rezolvați întârzierile

O oprire la care camionul ajunge prea târziu rămâne pe rută. Coloana **Întârziere (min)** arată minutele, iar mesajul galben numește adresele.

![Cursa cu două opriri întârziate, cu mesajul galben și coloana Întârziere încadrate](images/ruta_05_oprire_intarziata.png)

- Alegeți o soluție:
  - setați **Ora plecării** mai devreme;
  - mutați oprirea mai sus în listă;
  - bifați **Ignoră intervalul** pe oprire, dacă v-ați înțeles cu clientul.
- Apăsați **Actualizează orele** sau **Calculează ruta**.

Bifa **Ignoră intervalul** este valabilă doar pentru această cursă.

## Rezultat

Toate opririle au o oră de sosire, iar mesajul albastru a dispărut. Ordinea opririlor este folosită și de [planul de încărcare](plan-de-incarcare.md), și de telefonul șoferului.

În lista **Curse** puteți afișa coloanele **Distanță (km)** și **Întoarcere la depozit**, din meniul de coloane aflat în dreapta listei.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „Adresa depozitului … nu are coordonate” | Completați coordonatele pe contactul depozitului, în pagina **Atribuire partener**. |
| „Fără coordonate, în afara rutei: …” | Completați adresa sau coordonatele, apoi calculați din nou. Până atunci, adresele stau la finalul listei. |
| „Nicio adresă din … nu are coordonate.” | Completați strada și localitatea pe adresele de livrare. |
| „Niciun server de hărți nu a răspuns…” | Distanțele sunt estimate din linii drepte. Anunțați administratorul Odoo. |
| „Încărcătura are … kg, peste cele … kg ale vehiculului.” | Alegeți alt vehicul sau mutați livrări. |
| „Camionul se întoarce la …, după ora de întoarcere a vehiculului.” | Plecați mai devreme sau mutați livrări în altă cursă. |
| „Lotul este în …. Calculați ruta pe cursă.” | Deschideți cursa și calculați ruta acolo. |
| „Cursa a plecat, deci ruta nu se mai poate recalcula.” | Ruta rămâne cea de la plecare. |
| Camionul pleacă seara | Odoo folosește intervalele din dimineața următoare, dacă încep în cel mult 12 ore de la plecare. |

Avertizările nu opresc plecarea cursei. Odoo nu verifică timpii de condus și de odihnă și nici restricțiile de tonaj de pe traseu.

**Proces:** DS004
