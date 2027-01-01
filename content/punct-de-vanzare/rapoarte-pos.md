# Rapoartele punctului de vânzare

Rapoartele arată ce s-a vândut, cine a vândut, cum s-a încasat și ce intră în declarații.

## Înainte de a începe

- Casele din perioada analizată sunt închise.
- Aveți drepturi de responsabil în aplicația **Punct de vânzare**.

## 1. Analizați vânzările

- Deschideți **Punct de vânzare → Raportare → Comenzi**.
- Din lista de filtre ①, alegeți perioada și gruparea: **Produs**, **Categorie produs**, **Angajat** sau **Metoda de plată**.
- Comutați pe tabelul pivot ② pentru totaluri pe rânduri și coloane.
- Din **Indicatori** ③, alegeți valorile afișate.

![Analiza comenzilor ca tabel pivot, grupată pe produse](images/rap_02_comenzi.png)

Pentru o analiză folosită des, apăsați **Salvează filtrul actual** în lista de filtre.

Dacă urmăriți vânzările fiecărui casier, grupați după **Angajat**, nu după **Operator**. Operatorul este utilizatorul conectat pe calculator.

## 2. Verificați sesiunile

- Deschideți **Punct de vânzare → Comenzi → Sesiuni**.
- Comparați soldul final numărat ① cu soldul teoretic ② și verificați starea ③.

![Lista sesiunilor cu soldul final, soldul teoretic și starea](images/rap_01_sesiuni.png)

Butonul **Plăți** din sesiune arată încasările pe metode.

## 3. Tipăriți raportul de vânzări

- Deschideți **Punct de vânzare → Raportare → Detalii vânzări**.
- Alegeți perioada ① și punctele de vânzare ②.
- Apăsați **Tipăriți** ③.

![Fereastra Detalii vânzări cu perioada și punctul de vânzare](images/rap_04_detalii.png)

Pentru o singură casă și o singură zi, folosiți **Punct de vânzare → Raportare → Raport sesiune**.

## 4. Verificați datele pentru declarația 394

Declarația 394 preia bonurile fiscale din punctul de vânzare. Vânzările cu factură intră în declarație prin factură, nu prin bon.

- Comparați numărul de bonuri și totalurile cu rapoartele Z ale lunii.
- Verificați că fiecare casă are seria și NUI-ul completate.
- Continuați cu [Declarația 394](../contabilitate/declaratia-394-d394-generare-verificare-si-depunere.md).

## 5. Predați datele la contabilitate

Dacă evidența contabilă se ține în SAGA, datele se trimit prin [exportul către SAGA](../contabilitate/export-date-contabile-catre-saga.md). Exportați după închiderea tuturor caselor din lună.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Totalul din raport diferă de raportul Z | Verificați retururile. Ele scad din vânzările din Odoo, dar nu apar pe raportul Z. |
| Lipsește vânzarea unei zile | Verificați perioada și filtrul pe punctul de vânzare. |
| Vreți TVA-ul pe cote al unei zile | Folosiți defalcarea din [raportul Z din Odoo](inchidere-casa-raport-z.md). |

## Articole conexe

- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)

**Proces:** PS012
