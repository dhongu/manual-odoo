# Bon fiscal din punctul de vânzare

La vânzarea în magazin, Odoo pregătește bonul fiscal pentru casa de marcat odată cu validarea plății. Casierul vinde, încasează și verifică bonul fără să tasteze din nou produsele pe casă.

## Înainte de a începe

- Casa de marcat este configurată în Odoo (vedeți [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)).
- Sesiunea este deschisă (vedeți [Închiderea casei și raportul Z](inchidere-casa.md)).
- Programul casei de marcat de pe calculator este pornit, pentru transportul prin fișier.

## 1. Adăugați produsele

- Deschideți punctul de vânzare și apăsați pe produsele cumpărate.

Odoo adună produsele pe bon și calculează **Total**.

![Ecranul de vânzare cu două căni și o agendă pe bon, totalul și butonul Plată](images/bon_01_vanzare.png)

- Apăsați **Plată**.

## 2. Încasați și validați

- Alegeți metoda de plată, de exemplu **Numerar** sau **Card**, și verificați suma.
- Apăsați **Validează**.

Odoo afișează ecranul **Valoare plătită**.

![Ecranul de plată cu metoda Numerar aleasă și butoanele Client, Factură și Validează](images/bon_02_plata.png)

Cu transportul prin fișier, browserul descarcă fișierul bonului, iar programul casei îl preia. Cu agentul local, comanda ajunge direct la casă.

**Atenție:** documentul tipărit cu butonul **Tipăriți** nu este bon fiscal. Nu îl dați clientului în locul bonului.

- Verificați că bonul a ieșit din casă, apoi apăsați **Continuați**.

## 3. Verificați bonul în Odoo

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și apoi comanda.
- Deschideți fila **Fiscalizare AMEF**.

Cu agentul sau driverul local, casa răspunde, iar **Stare fiscalizare** arată **Bon emis**. Odoo păstrează **Serie bon fiscal** și **Număr bon fiscal**. Fila **Date ECR** păstrează conținutul fișierului trimis casei.

![Comanda cu fila Fiscalizare AMEF, starea Bon emis, seria și numărul bonului](images/bon_03_bon_emis.png)

Cu transportul prin fișier, Odoo nu primește răspuns de la casă, iar **Stare fiscalizare** rămâne goală. Verificați bonul tipărit și, pentru evidență, înregistrați numărul lui (pasul 5).

## 4. Rezolvați eroarea casei de marcat

Dialogul **Eroare casă de marcat** apare când casa sau agentul răspunde cu o eroare, de exemplu „Lipsă hârtie”.

![Dialogul Eroare casă de marcat cu mesajul Lipsă hârtie și butoanele de reluare](images/bon_04_eroare.png)

- Remediați cauza, de exemplu puneți hârtie în casă.
- Verificați dacă bonul a ieșit deja din casă.
- Apăsați **Reîncearcă** doar dacă bonul nu a ieșit.

**Atenție:** reluarea unui bon deja tipărit dublează vânzarea pe casă.

Dacă bonul nu a ieșit, butonul **Descarcă și procesează manual** descarcă fișierul bonului, pentru a-l prelua cu programul casei.

## 5. Înregistrați numărul unui bon emis de casă

Folosiți acest pas când bonul a ieșit din casă, dar Odoo nu are numărul lui. Așa este mereu la transportul prin fișier.

- Deschideți comanda, fila **Fiscalizare AMEF**.
- Completați **Serie bon fiscal** cu seria fiscală a casei și **Număr bon fiscal** cu numărul de pe bon.
- Apăsați **Înregistrează bon fiscal**.

**Stare fiscalizare** devine **Bon emis**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Fișierul bonului nu ajunge la casă | Verificați că bonul nu a ieșit, apoi deschideți comanda și apăsați **Descarcă bonul**. |
| Bonul nu a ieșit din casă | Verificați pe casă, apoi apăsați **Retipărește bonul fiscal** pe comandă. |
| Clientul vrea încă un exemplar al bonului | Casa nu emite copii ale bonului. Nu folosiți **Retipărește bonul fiscal**: butonul emite un bon nou și dublează vânzarea. La cerere, emiteți factură. |
| Casa de marcat este defectă | Anunțați imediat service-ul. Până la reparare, treceți vânzările în registrul special și dați clientului chitanță, iar la cerere factură. |
| Clientul firmă cere codul fiscal pe bon | Unele case îl tipăresc. Vedeți setarea **Tipărește codul fiscal al clientului pe bon**. Peste 100 euro cu TVA, emiteți factură. |
| Clientul cere factură | Alegeți clientul și activați **Factură** pe ecranul de plată. |
| Clientul returnează marfa | Vedeți [Retururi în magazin](retururi-pos.md). |
| Clientul schimbă marfa | Faceți returul și vânzarea nouă ca două operațiuni separate. |
| Plată cu cardul sau online | Vedeți **Plata cu cardul și plata online la vânzare**. |

## Articole conexe

- [Bon fiscal din punctul de vânzare: configurare](bon-pos-configurare.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Retururi în magazin](retururi-pos.md)
