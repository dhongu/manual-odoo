# Închiderea casei și raportul Z

La sfârșitul zilei, casierul numără sertarul, emite raportul Z pe casa de marcat și închide casa în Odoo. Închiderea compară banii din sertar cu vânzările zilei și trece încasările în contabilitate.

## Înainte de a începe

- Toate comenzile zilei sunt plătite sau anulate.
- Fiecare vânzare are bonul fiscal ieșit din casa de marcat.
- Casierul are dreptul să închidă casa (vedeți [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md)).

## 1. Numărați sertarul

- Apăsați **☰** în partea de sus a ecranului, apoi **Închide casa** ①.

![Meniul casierului cu opțiunea Închide casa](images/z_02_meniu_casier.png)

Fereastra de închidere arată sumele așteptate pe fiecare metodă de plată, calculate din vânzări și din mișcările de numerar.

- Numărați banii din sertar și completați suma la **Numărare numerar** ①.
- Comparați totalul plăților cu cardul cu raportul tipărit de terminalul băncii.
- Verificați **Diferență** ②. Dacă nu este zero, renumărați înainte de a merge mai departe.

![Fereastra Închidere casă cu suma numărată, diferența și nota de închidere](images/z_03_inchidere.png)

## 2. Emiteți raportul Z

- Emiteți raportul Z pe casa de marcat în fiecare zi de lucru, după ultima vânzare.
- Dacă aparatul primește comenzi din Odoo, puteți apăsa **Tipărire Z** direct în fereastra de închidere.

**Tipărire X** scoate un raport intermediar, util pentru verificări în timpul zilei, și nu închide ziua fiscală. **Tipărire Z** închide ziua fiscală și nu se poate anula.

Când legătura cu casa de marcat se face prin fișier, browserul descarcă fișierul comenzii, iar programul casei îl preia și tipărește raportul.

## 3. Închideți casa

- Dacă a rămas o diferență, scrieți explicația la **Notă închidere** ③, ca responsabilul și contabilul să o înțeleagă.
- Apăsați **Închide casa** ④ pentru a încheia ziua.
- La o diferență, Odoo cere confirmarea. Apăsați **Continuă oricum** ① numai după ce ați renumărat banii.

![Mesajul Diferență plăți cu butonul Continuă oricum](images/z_03b_diferenta.png)

Odoo înregistrează diferența în contabilitate. Anunțați contabilul în aceeași zi pentru orice lipsă sau plus.

:::{warning}
Nu completați lipsa din banii dumneavoastră și nu scoateți plusul din sertar, deoarece diferența reală nu s-ar mai vedea.
:::

## 4. Rezolvați blocarea închiderii

Odoo refuză închiderea dacă o comandă are starea **Eroare fiscalizare**, adică nu are bon fiscal confirmat. La casă apare doar mesajul **Eroare la închiderea sesiunii**, iar motivul exact se vede în sesiune.

- Deschideți **Punct de vânzare → Comenzi → Sesiuni** și alegeți sesiunea care nu se închide.
- Apăsați **Închideți sesiunea & postați intrările** și citiți mesajul, care numește comenzile cu probleme.

![Mesajul care refuză închiderea sesiunii din cauza unei comenzi fără bon fiscal](images/z_04_blocare.png)

- Deschideți fiecare comandă numită în mesaj, la fila **Fiscalizare AMEF**, și verificați la aparat dacă bonul a ieșit.
- Dacă bonul a ieșit, înregistrați seria și numărul lui (vedeți [Bon fiscal din punctul de vânzare](bon-pos.md#5-înregistrați-numărul-unui-bon-emis-de-casă)).
- Dacă bonul nu a ieșit, emiteți-l din comandă.
- Dacă aparatul este defect, treceți vânzarea în registrul special și dați clientului chitanță. Apoi responsabilul bifează **Eroare justificată** pe comandă.
- După ce ați rezolvat toate comenzile, închideți din nou sesiunea.

:::{important}
O comandă cu **Stare fiscalizare** goală nu blochează închiderea. Când legătura se face prin fișier, toate comenzile rămân așa, chiar dacă bonul nu a ieșit. De aceea, comparați zilnic comenzile cu casa de marcat.
:::

## 5. Verificați sesiunea

- În **Punct de vânzare → Comenzi → Sesiuni**, comparați soldul final numărat ① cu soldul teoretic ②.
- Verificați că starea este **Închis & Postat** ③, adică încasările au ajuns în contabilitate.

![Lista sesiunilor cu soldul final, soldul teoretic și starea](images/rap_01_sesiuni.png)

Butonul **Elemente jurnal** din sesiune arată nota contabilă, cu veniturile, TVA-ul și încasările zilei. Contabilul o verifică.

- Predați raportul Z tipărit la contabilitate. El se păstrează 5 ani, iar registrul special 10 ani.
- Treceți cifrele raportului Z în Odoo, pentru a le compara cu vânzările (vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți **Închide casa** | Verificați drepturile casierului în setări, apoi apăsați **Reîncarcă datele** la casă. |
| Diferența depășește limita permisă | Renumărați banii. Dacă diferența rămâne, închiderea o face un responsabil. |
| Ați uitat să înregistrați o plată din casă | Apăsați **Scoate / Pune bani** în fereastra de închidere, înregistrați plata, apoi renumărați. |
| Casa de marcat are bonuri care nu sunt în Odoo | Nu modificați comenzile existente. Anunțați contabilul și responsabilul. |

## Articole conexe

- [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)
- [Deschiderea casei și mișcările de numerar](deschidere-casa.md)
- [Registrul de casă](../casierie/01-registrul-de-casa.md)

**Proces:** PS010
