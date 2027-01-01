# Închiderea casei și raportul Z

La sfârșitul zilei, casierul numără sertarul, închide casa în Odoo și emite raportul Z pe casa de marcat.

## Înainte de a începe

- Toate comenzile sunt plătite sau anulate.
- Fiecare vânzare are bonul fiscal ieșit din casă.
- Casierul are dreptul să închidă casa (vedeți [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md)).

## 1. Numărați sertarul

- Apăsați **☰**, apoi **Închide casa** ①.

![Meniul casierului cu opțiunea Închide casa](images/z_02_meniu_casier.png)

- Numărați banii și completați **Numărare numerar** ①.
- Comparați totalul plăților cu cardul cu raportul terminalului băncii.
- Verificați **Diferență** ②. Dacă nu este zero, renumărați.

![Fereastra Închidere casă cu suma numărată, diferența și nota de închidere](images/z_03_inchidere.png)

## 2. Emiteți raportul Z

- Emiteți raportul Z pe casa de marcat în fiecare zi de lucru, după ultima vânzare.
- Dacă aparatul primește comenzi din Odoo, apăsați **Tipărire Z** în fereastra de închidere.

**Tipărire X** scoate un raport intermediar, care nu închide ziua fiscală. **Tipărire Z** închide ziua fiscală și nu se poate anula.

Cu transportul prin fișier, browserul descarcă fișierul comenzii, iar programul casei îl preia.

## 3. Închideți casa

- Dacă a rămas o diferență, scrieți explicația la **Notă închidere** ③.
- Apăsați **Închide casa** ④.
- La o diferență, Odoo cere confirmarea. Apăsați **Continuă oricum** ① numai după ce ați renumărat.

![Mesajul Diferență plăți cu butonul Continuă oricum](images/z_03b_diferenta.png)

Odoo înregistrează diferența în contabilitate. Anunțați contabilul în aceeași zi pentru orice lipsă sau plus.

**Atenție:** nu completați lipsa din banii dumneavoastră și nu scoateți plusul din sertar.

## 4. Rezolvați blocarea închiderii

Odoo refuză închiderea dacă o comandă are starea **Eroare fiscalizare**. La casă apare doar **Eroare la închiderea sesiunii**. Motivul exact se vede în sesiune.

- Deschideți **Punct de vânzare → Comenzi → Sesiuni** și apoi sesiunea.
- Apăsați **Închideți sesiunea & postați intrările** și citiți mesajul, care numește comenzile.

![Mesajul care refuză închiderea sesiunii din cauza unei comenzi fără bon fiscal](images/z_04_blocare.png)

- Deschideți comanda, fila **Fiscalizare AMEF**.
- Dacă bonul a ieșit din casă, înregistrați seria și numărul lui (vedeți [Bon fiscal din punctul de vânzare](bon-pos.md#5-înregistrați-numărul-unui-bon-emis-de-casă)).
- Dacă bonul nu a ieșit, emiteți-l.
- Dacă aparatul este defect, treceți vânzarea în registrul special și dați clientului chitanță. Apoi responsabilul bifează **Eroare justificată**.
- Închideți din nou sesiunea.

**Atenție:** o comandă cu **Stare fiscalizare** goală nu blochează închiderea. Cu transportul prin fișier, așa rămân comenzile chiar dacă bonul nu a ieșit. Comparați comenzile zilei cu casa de marcat.

## 5. Verificați sesiunea

- În **Punct de vânzare → Comenzi → Sesiuni**, comparați soldul final numărat ① cu soldul teoretic ②.
- Verificați că starea este **Închis & Postat** ③.

![Lista sesiunilor cu soldul final, soldul teoretic și starea](images/rap_01_sesiuni.png)

Butonul **Elemente jurnal** din sesiune arată nota contabilă: veniturile, TVA-ul și încasările. Contabilul o verifică.

- Predați raportul Z tipărit la contabilitate. Se păstrează 5 ani, iar registrul special 10 ani.
- Treceți cifrele raportului Z în Odoo (vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți **Închide casa** | Verificați drepturile casierului, apoi apăsați **Reîncarcă datele**. |
| Diferența depășește limita permisă | Renumărați. Dacă diferența rămâne, închiderea o face un responsabil. |
| Ați uitat să înregistrați o plată din casă | Apăsați **Scoate / Pune bani** în fereastra de închidere, apoi renumărați. |
| Casa de marcat are bonuri care nu sunt în Odoo | Nu modificați comenzile. Anunțați contabilul și responsabilul. |

## Articole conexe

- [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)
- [Deschiderea casei și mișcările de numerar](deschidere-casa.md)
- [Registrul de casă](../casierie/01-registrul-de-casa.md)

**Proces:** PS010
