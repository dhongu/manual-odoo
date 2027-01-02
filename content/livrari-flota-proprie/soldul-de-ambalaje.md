# Soldul de ambalaje și cărucioarele la clienți

Acest articol descrie cum vedeți ce ambalaje au clienții, cum găsiți cărucioarele ținute prea mult și cum corectați evidența.

Evidența se completează singură din livrările și retururile validate. Nu completați nimic separat.

## Înainte de a începe

- Evidența este pornită. Vedeți [Ambalaje returnabile](ambalaje-returnabile.md).
- Aveți drept de utilizator în aplicația **Inventar**. Corecțiile cer rolul **Birou distribuție**.

## 1. Consultați soldurile

- Deschideți **Inventar → Operații → Planificare curse → Solduri de ambalaje**.

![Soldurile de ambalaje, cu coloanele La client acum și Poate returna și butoanele Istoric și Transferuri](images/amb_02_solduri.png)

| Coloană | Ce arată |
|---|---|
| **Poate returna** | soldul de acum al clientului, pentru toate adresele lui |
| **La client acum** | cât nu s-a întors, inclusiv ambalajele expirate, pe care clientul le are, dar nu le mai poate returna |
| **Expiră la sfârșitul lunii** | cât iese din sold dacă nu se întoarce nimic până atunci |
| **Livrat**, **Returnat**, **Expirat**, **Corectat** | din ce se compune soldul |

Soldul nu scade sub zero. Dacă un client returnează mai mult decât are, soldul devine zero.

## 2. Verificați din ce vine un sold

- Apăsați **Istoric** pe rândul clientului.

La un retur mai mare decât soldul, **Cantitate transferată** arată câte ambalaje s-au întors, iar **Cantitate** arată câte s-au scăzut.

![Istoricul ambalajelor, cu livrări, retururi, o expirare și o corecție](images/amb_03_istoric.png)

Pentru documentele din spatele soldului, apăsați **Transferuri**. Lista arată livrările și retururile clientului cu acel ambalaj.

Ajungeți la sold și din fișa clientului, cu butonul **Ambalaje de returnat**.

## 3. Înțelegeți expirarea

Expirarea este oprită implicit. Dacă firma a activat-o, returul scade întâi ambalajele cele mai vechi. Exemplu cu 3 luni:

| Data | Operațiune | Cantitate | Sold |
|---|---|---:|---:|
| ianuarie | livrare | +100 | 100 |
| martie | livrare | +40 | 140 |
| martie | retur | −70 | 70 |
| sfârșit de aprilie | expiră restul din ianuarie | −30 | 40 |

Odoo nu facturează ambalajele expirate. Dacă firma le facturează, creați factura separat.

## 4. Găsiți cărucioarele

- Deschideți **Inventar → Operații → Planificare curse → Cărucioare la clienți**.
- Pentru cărucioarele ținute prea mult, aplicați filtrul **Mai mult de 30 de zile**.

![Cărucioarele aflate la clienți, cu numărul de zile și coloana În verificare încadrate](images/amb_04_carucioare_la_clienti.png)

Lista arată adresa, livrarea și numărul de zile. Un rând portocaliu este un cărucior luat de șofer, pe care depozitul nu l-a verificat încă. Filtrele **În verificare** și **Necolectate** separă cele două situații.

Pe fișa clientului, butonul **Cărucioare** arată doar cărucioarele lui.

Dacă știți numărul căruciorului, deschideți direct numărul de serie. Mesajul de sus arată dacă este în verificare.

![Căruciorul luat de șofer, cu mesajul că depozitul nu l-a verificat](images/amb_05_carucior_in_verificare.png)

## 5. Corectați un sold

Corectați soldul doar după ce ați stabilit cantitatea cu clientul.

- Deschideți **Inventar → Operații → Planificare curse → Istoric ambalaje** și apăsați **Nou(ă)**.
- Selectați clientul și ambalajul.
- Scrieți cantitatea: cu plus, clientul poate returna mai mult; cu minus, mai puțin.
- Completați **Motiv** și salvați.

O corecție salvată nu se modifică și nu se șterge. Pentru a o îndrepta, adăugați încă una.

## 6. Corectați locul unui cărucior

- Deschideți **Inventar → Operații → Planificare curse → Corecții cărucioare** și apăsați **Nou(ă)**.
- Selectați căruciorul și completați motivul.
- Selectați adresa la care se află. Fără adresă, căruciorul nu mai este la niciun client.

:::{note}
Corecția nu schimbă stocul. Dacă un cărucior pierdut apare din nou în depozit, adăugați-l în stoc printr-un retur.
:::

## 7. Verificați ambalajele care pleacă într-o zi

Acest tabel ajută depozitul să pregătească lăzile și tăvile.

- Deschideți **Inventar → Operații → Planificare curse → Ambalaje returnabile**.
- Pentru o singură zi, filtrați după **Data planificării**.

![Ambalajele returnabile care pleacă, pe zonă și client](images/base_20_ambalaje_pe_client.png)

Tabelul include și livrările nealocate. Înainte de validare arată cantitatea planificată, iar după validare cantitatea plecată.

## 8. Arătați clientului situația pe aviz

Avizul de livrare are două tabele sub produse. Clientul vede și semnează aceleași cifre pe care le aveți dumneavoastră.

- Deschideți livrarea validată și apăsați **Tipărește**.

![Avizul de livrare, cu ambalajele de returnat și cărucioarele de la adresă](images/amb_10_aviz.png)

| Tabel | Ce arată |
| --- | --- |
| **Ambalaje de returnat** | cât s-a livrat acum și cât mai poate returna clientul, pentru toate adresele lui |
| **Cărucioare la această adresă** | numerele de serie, data livrării și cărucioarele preluate, în verificare |

La închiderea opririi, Odoo salvează cifrele. Un aviz tipărit mai târziu arată ce a semnat clientul, nu soldul de acum. Pentru soldul de acum, folosiți pasul 1.

Livrările care nu sunt într-o cursă arată cifrele din ziua tipăririi.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „… are doar … x …, deci corecția este prea mare.” | Micșorați cantitatea. Soldul nu poate fi negativ. |
| „Cantitatea unei corecții nu poate fi zero.” | Scrieți cantitatea, cu plus sau cu minus. |
| „Căruciorul … a fost mișcat după această dată, deci corecția nu are efect.” | Alegeți o dată mai târzie decât ultima lui mișcare. |
| Avizul tipărit din nou arată alt sold decât lista | Este corect: avizul păstrează cifrele de la închiderea opririi. |
| **La client acum** este mai mare decât **Poate returna** | Diferența este formată din ambalaje expirate. |
| Un ambalaj livrat nu apare în sold | Verificați dacă era pe livrare și dacă produsul are bifa **Ambalaj returnabil**. |
| Clientul spune că a predat un cărucior | Verificați filtrul **În verificare** și verificarea cursei din ziua respectivă. |
| Aceeași adresă este folosită de doi clienți | Soldul aparține firmei de pe comanda de vânzare. |

**Proces:** DS009
