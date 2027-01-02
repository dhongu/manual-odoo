# Încărcarea și plecarea cursei

Acest articol descrie lucrul depozitului în ziua plecării: pregătirea ambalajelor, validarea livrărilor, încărcarea camionului și pornirea cursei.

## Înainte de a începe

- Cursa este în starea **Pregătită** și are vehicul. Vedeți [Planificarea curselor zilei](planificarea-curselor.md).
- Aveți [fișa de încărcare](plan-de-incarcare.md) tipărită, dacă livrați pe cărucioare sau paleți.
- Aveți drept de utilizator în aplicația **Inventar**. Pentru pornirea cursei și mutarea livrărilor aveți nevoie de rolul **Planificator**.

## 1. Adăugați ambalajele pe livrare

Ambalajele care nu sunt pe livrare nu apar în soldul clientului. Adăugați-le înainte de validare.

- Deschideți livrarea din pagina **Livrări** a cursei.
- În pagina **Operații**, adăugați câte o linie pentru fiecare fel de ladă sau tavă.
- Adăugați cărucioarele și completați numărul de serie al fiecăruia.

![Livrarea cu marfă, lăzi, tăvi și un cărucior, cu butonul Validează încadrat](images/amb_06_ambalaje_pe_livrare.png)

## 2. Validați livrarea

- Verificați cantitățile și apăsați **Validează**. Un lot se validează la fel, de pe lot.

Marfa iese din stoc. **Starea distribuției** devine **Așteaptă încărcarea**, iar ambalajele apar la client.

Dacă livrați doar o parte, restanța nu intră în cursă. O găsiți în **Livrări nealocate**, cu aceeași zonă.

:::{important}
Dacă validați separat o livrare dintr-un lot, ea iese din lot, dar rămâne în cursă. Marcați-o separat ca încărcată.
:::

## 3. Încărcați camionul

- Urmați tabelul **Ordinea încărcării** din fișă: ultima oprire se încarcă prima.
- După ce marfa este în camion, apăsați **Încărcată** pe livrare sau pe lot.

![Livrarea validată, cu butonul Încărcată și Starea distribuției încadrate](images/base_12_livrare_de_incarcat.png)

Puteți apăsa **Încărcată** și pe rândul livrării, în pagina **Livrări** a cursei. Dacă livrarea este într-un lot, se marchează tot lotul.

## 4. Porniți cursa

- Deschideți cursa și comparați grupul **Livrări pe stări** cu ce este în camion.
- Apăsați **Pornește cursa**.

![Cursa pregătită, cu butonul Pornește cursa și numărul livrărilor încărcate](images/base_13_cursa_pregatita.png)

Livrările încărcate trec în starea **Pe drum**. Butonul apare doar pentru rolul **Planificator**. Cursa poate fi pornită și de șofer, de pe telefon. Stabiliți în firmă cine apasă butonul.

:::{warning}
După plecare, livrările nu se mai pot muta în altă cursă, iar ruta și planul de încărcare nu se mai schimbă.
:::

## Ce se întâmplă cu marfa rămasă în depozit

Dacă o livrare validată nu a fost încărcată, cursa poate pleca fără ea. Mesajul „Nu sunt în camion” o numește.

- Așteptați până când cursa devine **Finalizată**.
- Deschideți livrarea, pagina **Informații suplimentare**, și selectați altă **Cursă**. Dacă este într-un lot, schimbați cursa pe lot.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „Cursa nu poate pleca. Aceste transferuri nu sunt validate: …” | Validați transferurile sau scoateți-le din cursă. |
| „Cursa nu poate pleca. Nicio livrare nu este marcată ca încărcată.” | Apăsați **Încărcată** pe livrările din camion. |
| „Treceți … în starea Pregătită înainte de plecare.” | Apăsați **Marchează pregătită**, apoi porniți cursa. |
| „Validați aceste transferuri înainte de încărcare: …” | Validați toate livrările din lot, apoi apăsați **Încărcată**. |
| „Camionul a plecat deja, deci aceste livrări nu mai pot fi încărcate: …” | După finalizarea cursei, mutați livrarea în altă cursă. |
| Ați apăsat **Încărcată** din greșeală | O persoană cu rolul **Birou distribuție** apasă **Resetează starea** pe livrare. |

Urmează [Ziua șoferului](ziua-soferului.md).

**Proces:** DS005
