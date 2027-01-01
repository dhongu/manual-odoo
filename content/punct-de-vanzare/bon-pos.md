# Bon fiscal din punctul de vânzare

La vânzarea în magazin, Odoo pregătește bonul fiscal odată cu validarea plății. Casierul nu mai introduce produsele și pe casa de marcat.

## Înainte de a începe

- Casa de marcat este configurată (vedeți [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)).
- Casa este deschisă (vedeți [Deschiderea casei și mișcările de numerar](deschidere-casa.md)).
- Programul casei de marcat de pe calculator este pornit.

## 1. Adăugați produsele

- Scanați codul de bare sau apăsați pe produs ①.
- Pentru altă cantitate, selectați linia, apăsați **Cant** și introduceți numărul.
- Pentru a șterge o linie, selectați-o și apăsați **⌫** până dispare.
- Verificați **Total**, apoi apăsați **Plată** ②.

![Ecranul de vânzare cu două căni și o agendă pe bon, totalul și butonul Plată](images/bon_01_vanzare.png)

## 2. Încasați și validați

- Alegeți metoda de plată ①, de exemplu **Numerar** sau **Card**.
- Verificați suma ②. La numerar, introduceți suma primită, iar Odoo calculează **Rest**.
- Apăsați **Validează** ③.

![Ecranul de plată cu metoda Numerar, suma și butonul Validează](images/bon_02_plata.png)

Clientul poate plăti o parte în numerar și restul cu cardul. Introduceți prima sumă, apoi alegeți a doua metodă.

Odoo afișează **Plata realizată cu succes**. Cu transportul prin fișier, browserul descarcă fișierul bonului, iar programul casei îl preia.

- Verificați că bonul fiscal a ieșit din casă și dați-l clientului.
- Apăsați **Comandă nouă**.

**Atenție:** documentul tipărit cu **Tipărește bon complet** nu este bon fiscal. Nu îl dați clientului în locul bonului.

## 3. Verificați bonul în Odoo

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și apoi comanda.
- Deschideți fila **Fiscalizare AMEF** ①.
- Verificați **Stare fiscalizare** ② și **Serie bon fiscal** ③.

![Comanda cu fila Fiscalizare AMEF, starea Bon emis, seria și numărul bonului](images/bon_03_bon_emis.png)

Cu transportul prin fișier, Odoo nu primește răspuns de la casă, iar **Stare fiscalizare** rămâne goală. Verificați bonul tipărit și, pentru evidență, înregistrați numărul lui (pasul 5).

## 4. Rezolvați eroarea casei de marcat

Dacă aparatul este legat direct de Odoo, o eroare deschide fereastra **Eroare casă de marcat**.

- Remediați cauza, de exemplu puneți hârtie în casă.
- Verificați dacă bonul a ieșit deja din casă.
- Apăsați **Reîncearcă** ① doar dacă bonul nu a ieșit.
- Dacă reluarea nu reușește, apăsați **Descarcă și procesează manual** ② și preluați fișierul cu programul casei.

![Fereastra Eroare casă de marcat cu mesajul Lipsă hârtie și butoanele de reluare](images/bon_04_eroare.png)

**Atenție:** reluarea unui bon deja tipărit dublează vânzarea pe casă.

## 5. Înregistrați numărul unui bon emis de casă

Folosiți acest pas când bonul a ieșit din casă, dar Odoo nu are numărul lui.

- Deschideți comanda, fila **Fiscalizare AMEF** ①.
- Completați **Serie bon fiscal** ② cu seria casei și **Număr bon fiscal** ③ cu numărul de pe bon.
- Apăsați **Înregistrează bon fiscal** ④.

![Comanda cu eroare de fiscalizare, seria și numărul completate și butonul de înregistrare](images/bon_05_inregistrare.png)

**Stare fiscalizare** devine **Bon emis**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul nu a ieșit din casă | Verificați pe casă, apoi apăsați **Retipărește bonul fiscal** pe comandă. |
| Clientul vrea încă un exemplar al bonului | Nu folosiți **Retipărește bonul fiscal**: butonul emite un bon nou și dublează vânzarea. La cerere, emiteți factură. |
| Casa de marcat este defectă | Anunțați imediat service-ul. Până la reparare, treceți vânzările în registrul special și dați clientului chitanță. Păstrați dovada anunțului și emiteți factură la cerere. |
| Clientul renunță înainte de plată | Apăsați **⋮**, apoi **Anulează comanda**. Operațiunea nu are efect fiscal. |
| Clientul cere factură | Vedeți [Vânzarea cu factură la casă](factura-la-casa.md). |
| Clientul returnează marfa | Vedeți [Retururi în magazin](retururi-pos.md). |
| Clientul schimbă marfa | Faceți returul și vânzarea nouă ca două operațiuni separate. |

## Articole conexe

- [Prețuri, reduceri și promoții la casă](preturi-casa.md)
- [Retururi în magazin](retururi-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)

**Proces:** PS006
