# Bon fiscal din punctul de vânzare

La vânzarea în magazin, Odoo pregătește bonul fiscal odată cu validarea plății și îl trimite la casa de marcat. Casierul lucrează astfel într-un singur loc și nu mai introduce produsele a doua oară, pe casa de marcat.

## Înainte de a începe

- Casa de marcat este legată de punctul de vânzare (vedeți [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)).
- Casa este deschisă, cu numerarul din sertar numărat (vedeți [Deschiderea casei și mișcările de numerar](deschidere-casa.md)).
- Programul casei de marcat este pornit pe calculator, deoarece el preia bonurile trimise de Odoo.

## 1. Adăugați produsele

Ecranul de vânzare are comanda în stânga și produsele în dreapta, grupate pe categorii. Pentru a pregăti comanda:

- Scanați codul de bare al produsului sau apăsați pe produs în listă ①. La fiecare apăsare, cantitatea crește cu o unitate.
- Dacă clientul cumpără mai multe bucăți, selectați linia, apăsați **Cant** și introduceți cantitatea. Tastatura de pe ecran apare după ce selectați o linie.
- Dacă ați adăugat un produs greșit, selectați linia lui și apăsați **⌫** până când linia dispare.
- Comparați **Total** cu produsele de pe tejghea, apoi apăsați **Plată** ② pentru a trece la încasare.

![Ecranul de vânzare cu două căni și o agendă pe bon, totalul și butonul Plată](images/bon_01_vanzare.png)

## 2. Încasați și validați

Ecranul de plată arată suma de încasat și metodele de plată configurate pentru casa dumneavoastră.

- Alegeți metoda cu care plătește clientul ①, de exemplu **Numerar** sau **Card**. Odoo propune întreaga sumă rămasă de plată ②.
- La plata în numerar, introduceți suma primită de la client, iar Odoo calculează restul pe care trebuie să îl dați înapoi.
- Apăsați **Validează** ③ pentru a încheia vânzarea și a trimite bonul fiscal la casa de marcat.

![Ecranul de plată cu metoda Numerar, suma și butonul Validează](images/bon_02_plata.png)

Clientul poate plăti și o parte în numerar, iar restul cu cardul. În acest caz, introduceți suma plătită prin prima metodă, apoi alegeți a doua metodă pentru diferență.

După validare, Odoo afișează ecranul **Valoare plătită**. Dacă legătura cu casa de marcat se face prin fișier, browserul descarcă fișierul bonului, iar programul casei îl preia și tipărește bonul.

Verificați că bonul fiscal a ieșit din casa de marcat și dați-l clientului, apoi apăsați **Continuați** pentru următoarea vânzare.

:::{important}
Documentul tipărit cu **Tipăriți** este doar un rezumat al comenzii, nu un bon fiscal. Nu îl dați clientului în locul bonului.
:::

## 3. Verificați bonul în Odoo

Odoo păstrează pe fiecare comandă starea bonului fiscal, astfel încât puteți verifica ulterior dacă bonul a fost emis.

- Deschideți **Punct de vânzare → Comenzi → Comenzi**, alegeți comanda și deschideți fila **Fiscalizare AMEF** ①.
- Verificați că **Stare fiscalizare** ② este **Bon emis** și că **Serie bon fiscal** ③ este seria casei dumneavoastră.

![Comanda cu fila Fiscalizare AMEF, starea Bon emis, seria și numărul bonului](images/bon_03_bon_emis.png)

Când legătura se face prin fișier, casa de marcat nu trimite răspuns în Odoo, deci **Stare fiscalizare** rămâne goală chiar dacă bonul a ieșit. În această situație, bonul tipărit este singura dovadă. Pentru evidență, puteți înregistra numărul lui, ca la pasul 5.

## 4. Rezolvați eroarea casei de marcat

Dacă aparatul este legat direct de Odoo și nu poate tipări bonul, apare fereastra **Eroare casă de marcat**, cu motivul primit de la aparat.

- Remediați cauza arătată în mesaj, de exemplu puneți hârtie în casa de marcat.
- Verificați la aparat dacă bonul a ieșit totuși, deoarece eroarea poate apărea și după tipărire.
- Dacă bonul nu a ieșit, apăsați **Reîncearcă** ① pentru a-l trimite din nou.
- Dacă reluarea nu reușește, apăsați **Descarcă și procesează manual** ② și preluați fișierul descărcat cu programul casei.

![Fereastra Eroare casă de marcat cu mesajul Lipsă hârtie și butoanele de reluare](images/bon_04_eroare.png)

:::{important}
Nu reluați un bon care a fost deja tipărit, deoarece vânzarea s-ar înregistra de două ori în casa de marcat.
:::

## 5. Înregistrați numărul unui bon emis de casă

Folosiți acest pas când bonul a ieșit din casa de marcat, dar Odoo nu are numărul lui. Situația apare după o eroare sau când legătura cu aparatul se face prin fișier.

- Deschideți comanda și fila **Fiscalizare AMEF** ①.
- Completați **Serie bon fiscal** ② cu seria casei de marcat și **Număr bon fiscal** ③ cu numărul tipărit pe bon.
- Apăsați **Înregistrează bon fiscal** ④, iar **Stare fiscalizare** devine **Bon emis**.

![Comanda cu eroare de fiscalizare, seria și numărul completate și butonul de înregistrare](images/bon_05_inregistrare.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Fișierul bonului nu a ajuns la casa de marcat | Verificați că bonul nu a ieșit, apoi deschideți comanda și apăsați **Descarcă bonul**. |
| Bonul nu a ieșit din casa de marcat | Verificați întâi la aparat că bonul lipsește, apoi deschideți comanda și apăsați **Retipărește bonul fiscal**. |
| Clientul vrea încă un exemplar al bonului | Nu folosiți **Retipărește bonul fiscal**, deoarece butonul emite un bon nou și dublează vânzarea. La cerere, emiteți factură. |
| Casa de marcat este defectă | Anunțați imediat service-ul și păstrați dovada anunțului. Până la reparare, treceți vânzările în registrul special și dați clientului chitanță, iar la cerere factură. |
| Clientul renunță înainte de plată | Apăsați **⋮**, apoi **Anulează comanda**. Operațiunea nu are efect fiscal, fiindcă bonul nu a fost emis. |
| Clientul cere factură | Alegeți clientul înainte de plată și urmați pașii din [Vânzarea cu factură la casă](factura-la-casa.md). |
| Clientul returnează marfa | Faceți returul din comanda inițială, ca în [Retururi în magazin](retururi-pos.md). |
| Clientul schimbă marfa | Faceți returul și vânzarea nouă ca două operațiuni separate, ca fiecare să aibă documentele ei. |

## Articole conexe

- [Prețuri, reduceri și promoții la casă](preturi-casa.md)
- [Retururi în magazin](retururi-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)

**Proces:** PS006
