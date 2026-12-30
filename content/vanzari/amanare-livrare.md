# Amânarea livrării până la încasare

La vânzările cu plata în avans, depozitul nu trebuie să expedieze marfa înainte de încasare. Pentru aceasta, puteți amâna livrarea unei comenzi. O livrare amânată nu se poate valida.

Amânarea nu generează note contabile. Articolul este pentru operatorul de vânzări și pentru gestionarul de depozit.

Pentru clienții care cumpără pe credit, vedeți articolul [Control limită de credit pentru parteneri](limita-de-credit/01-control-limita-de-credit.md).

## Înainte de a începe

Configurarea se face o singură dată, de un administrator.

**Plata online.** Folosiți această setare ca Odoo să amâne și să elibereze singur livrarea.

- Deschideți **Vânzări → Configurare → Plăți** și deschideți furnizorul de plată.
- Bifați **Livrare amânată**. Salvați.

![Furnizorul de plată cu bifa Livrare amânată](images/aml_01_furnizor_plata_livrare_amanata.png)

**Plata prin transfer bancar.** Folosiți această setare pentru comenzile unei echipe de vânzări.

- Deschideți **Vânzări → Configurare → Echipe** și deschideți echipa.
- Bifați **Amână livrarea pentru plata prin transfer**. Salvați.

![Echipa de vânzări cu bifa Amână livrarea pentru plata prin transfer](images/aml_02_echipa_vanzari_transfer.png)

## Când amână Odoo singur livrarea

Odoo verifică plata la confirmarea comenzii. Comanda trebuie să aibă o tranzacție de plată neîncasată. Apoi trebuie îndeplinită una dintre condiții:

- furnizorul de plată are bifa **Livrare amânată**;
- plata este prin **Transfer bancar**, iar echipa comenzii are bifa pentru transfer.

Odoo nu amână singur:

- o comandă fără tranzacție de plată, de exemplu una introdusă de un operator fără plată online;
- o comandă confirmată după ce plata este deja încasată.

În aceste cazuri, amânați livrarea manual, dacă este nevoie.

## 1. Amânați livrarea din comandă

**Cine face pasul:** operatorul de vânzări, cu dreptul **Inventar / Utilizator**.

- Deschideți **Vânzări → Comenzi → Comenzi** și deschideți comanda confirmată.
- Apăsați **Amână**.

![Comanda confirmată cu butonul Amână și butonul Livrare](images/aml_04_comanda_buton_amana.png)

Odoo amână toate livrările comenzii care nu sunt efectuate sau anulate. În locul butonului **Amână** apare **Eliberează**.

## 2. Verificați livrarea amânată

**Cine face pasul:** gestionarul de depozit.

- În comandă, apăsați butonul **Livrare**.

Livrarea are banda **Amânată** și bifa **Amânată**. Dacă produsele sunt rezervate, starea este **În așteptarea altei operații**. Câmpul **Stare disponibilitate** arată în continuare dacă aveți marfa.

![Livrare amânată, cu banda Amânată și Stare disponibilitate](images/aml_05_livrare_amanata.png)

Dacă apăsați **Validează**, Odoo afișează mesajul „Transferul ... este amânat”. Marfa rămâne în stoc.

![Mesajul afișat la validarea unei livrări amânate](images/aml_06_validare_refuzata.png)

## 3. Găsiți comenzile care așteaptă eliberarea

**Cine face pasul:** operatorul de vânzări.

- Deschideți **Vânzări → Comenzi → Comenzi**.
- În căutare, selectați filtrul **Livrare amânată**.

![Lista comenzilor cu filtrul Livrare amânată](images/aml_07_comenzi_filtru_amanate.png)

Lista arată comenzile cu cel puțin o livrare amânată. Pentru fiecare comandă, verificați dacă banii au ajuns.

În depozit, folosiți filtrul **Amânată** din **Inventar → Operații → Transferuri → Livrări**.

## 4. Eliberați livrarea după încasare

La plata online cu un furnizor cu **Livrare amânată**, Odoo eliberează singur livrarea când plata este confirmată.

La plata prin transfer bancar, verificați încasarea în extrasul de cont. Apoi:

- Deschideți comanda.
- Apăsați **Eliberează**.

![Comanda cu livrarea amânată și butonul Eliberează](images/aml_08_comanda_buton_elibereaza.png)

Odoo scoate amânarea de pe toate livrările comenzii. Aceasta include livrările amânate manual din depozit. O livrare cu produse rezervate revine în starea **Pregătit**, iar depozitul o poate valida.

La transfer bancar, confirmarea încasării pe comandă nu eliberează singură livrarea, dacă furnizorul nu are bifa **Livrare amânată**.

Continuați livrarea ca în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## 5. Vedeți ce puteți pregăti

- Deschideți **Inventar → Operații → Transferuri → Livrări**.
- Consultați coloana **Stare disponibilitate**.

![Lista livrărilor cu coloana Stare disponibilitate](images/aml_09_livrari_disponibilitate.png)

Coloana arată **Disponibil**, **Disponibil parțial** sau **Indisponibil**. La livrările efectuate sau anulate, coloana este goală. Puteți filtra lista după aceleași trei valori.

La politica de livrare **Când toate produsele sunt pregătite**, o rezervare parțială apare **Indisponibil**.

O livrare **Disponibil** poate fi totuși amânată. Verificați și coloana **Stare**.

## 6. Urmăriți coletul după expediere

- Deschideți livrarea efectuată.
- Consultați câmpul **Stare livrare**.

![Livrare efectuată cu câmpul Stare livrare](images/aml_10_livrare_stare_colet.png)

Câmpul poate avea una dintre aceste valori:

- **Ciornă** (valoarea de la început);
- **Pregătită în depozit**;
- **Avizat**;
- **În tranzit**;
- **În depozit curier**;
- **În livrare**;
- **Livrat**;
- **Refuzat**.

Puteți alege valoarea manual. O integrare cu firma de curierat o poate actualiza automat. Validarea livrării nu schimbă singură valoarea în **Livrat**.

În lista livrărilor, grupați după **Stare livrare** pentru a vedea coletele pe stări.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| „Transferul ... este amânat” la **Validează** | Verificați încasarea, apoi apăsați **Eliberează** pe comandă. |
| Nu vedeți butoanele **Amână** și **Eliberează** | Comanda nu are livrări sau nu aveți dreptul **Inventar / Utilizator**. Fără acest drept, lipsesc și acțiunile din lista comenzilor. |
| Vreți să amânați sau să eliberați mai multe comenzi | Selectați comenzile în listă. În meniul **Acțiuni**, alegeți **Amână livrarea** sau **Eliberează livrarea**. Odoo o aplică pe toate. |
| Trebuie amânat doar un transfer | Deschideți transferul și bifați **Amânată**. |
| Livrarea parțială creează o restanță | Restanța nu este amânată automat. Amânați-o din comandă, dacă este nevoie. |
