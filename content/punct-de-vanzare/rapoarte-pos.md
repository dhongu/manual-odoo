# Rapoartele punctului de vânzare

Rapoartele arată ce s-a vândut, cine a vândut și cum s-a încasat. Responsabilul de magazin le folosește pentru urmărirea vânzărilor, iar contabilul, pentru verificarea datelor care intră în declarații.

## Înainte de a începe

- Casele din perioada analizată sunt închise, altfel totalurile se mai pot schimba.
- Aveți drepturi de responsabil în aplicația **Punct de vânzare**.

## 1. Analizați vânzările

- Deschideți **Punct de vânzare → Raportare → Comenzi** pentru a vedea vânzările din toate casele.
- Din lista de filtre ①, alegeți perioada și gruparea: **Produs**, **Categorie produs**, **Angajat** sau **Metoda de plată**.
- Comutați pe tabelul pivot ② dacă vreți totaluri pe rânduri și coloane.
- Din **Indicatori** ③, alegeți valorile afișate în tabel.

![Analiza comenzilor ca tabel pivot, grupată pe produse](images/rap_02_comenzi.png)

Dacă folosiți des aceeași analiză, apăsați **Salvează căutarea** în lista de filtre, ca să o deschideți data viitoare dintr-o singură apăsare.

Pentru vânzările fiecărui casier, grupați după **Angajat**, nu după **Operator**. Operatorul este utilizatorul conectat pe calculator și poate fi același pentru mai mulți casieri.

## 2. Verificați sesiunile

O sesiune cuprinde vânzările unei case de la deschidere până la închidere.

- Deschideți **Punct de vânzare → Comenzi → Sesiuni** și alegeți sesiunea pe care o verificați.
- Apăsați **Plăți** ① pentru a vedea încasările pe metode, utile când comparați cardurile cu raportul băncii.
- Apăsați **Facturi** ② pentru a vedea facturile și notele contabile ale sesiunii.
- Verificați starea ③ și data închiderii ④.

![Sesiunea cu butoanele Plăți și Facturi, starea și data închiderii](images/rap_01_sesiuni.png)

În istoricul sesiunii rămân notele scrise de casier la deschidere și la închidere, utile când căutați cauza unei diferențe.

## 3. Tipăriți raportul de vânzări

- Deschideți **Punct de vânzare → Raportare → Detalii vânzări**.
- Alegeți perioada ① și verificați în tabel punctele de vânzare ② care intră în raport.
- Apăsați **Tipăriți** ③ pentru a obține documentul.

![Fereastra Detalii vânzări cu perioada și punctul de vânzare](images/rap_04_detalii.png)

Pentru o singură casă și o singură zi, folosiți **Punct de vânzare → Raportare → Raport sesiune**.

## 4. Verificați datele pentru declarația 394

Declarația 394 trebuie să cuprindă și bonurile fiscale din punctul de vânzare. Înainte de depunere, verificați că bonurile din casele închise apar în ea. Dacă lipsesc, anunțați consultantul. Vânzările cu factură intră în declarație prin factură, nu prin bon, deci nu se numără de două ori.

- Comparați numărul de bonuri și totalurile din Odoo cu rapoartele Z ale lunii.
- Verificați că fiecare punct de vânzare are completate seria și NUI-ul casei de marcat.
- Continuați cu pașii din [Declarația 394](../contabilitate/declaratia-394-d394-generare-verificare-si-depunere.md).

## 5. Predați datele la contabilitate

Dacă evidența contabilă se ține în SAGA, datele se trimit prin [exportul către SAGA](../contabilitate/export-date-contabile-catre-saga.md). Faceți exportul după închiderea tuturor caselor din lună, pentru ca nicio vânzare să nu rămână pe dinafară.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Totalul din raport diferă de raportul Z | Verificați retururile, deoarece ele scad din vânzările din Odoo, dar nu apar pe raportul Z. |
| Lipsește vânzarea unei zile | Verificați perioada aleasă și filtrul pe punctul de vânzare. |
| Vreți TVA-ul pe cote al unei zile | Folosiți defalcarea din [raportul Z din Odoo](inchidere-casa-raport-z.md). |

## Articole conexe

- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)

**Proces:** PS012
