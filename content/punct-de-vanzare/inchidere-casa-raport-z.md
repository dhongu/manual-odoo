# Închiderea casei: raportul Z în Odoo

Raportul Z din Odoo compară totalurile de pe casa de marcat cu vânzările din punctul de vânzare.

**Atenție:** raportul este doar o comparație. Vânzările sunt deja înregistrate la închiderea casei. Nu le înregistrați încă o dată după raportul Z. Raportul Z tipărit rămâne document contabil.

## Înainte de a începe

- Casa este închisă (vedeți [Închiderea casei și raportul Z](inchidere-casa.md)).
- Aveți raportul Z tipărit de casa de marcat.

## 1. Creați raportul

- Deschideți **Punct de vânzare → Fiscalizare AMEF → Rapoarte Z** și apăsați **Nou(ă)**.
- Alegeți **Punct de lucru** ① și **Sesiune POS** ②.
- Completați **Număr raport Z (AMEF)** ③ cu numărul de pe raportul tipărit.
- Apăsați **Calculează din sesiune** ④.

![Raportul Z cu sesiunea, numărul, totalul declarat și sumele pe tipuri de plată](images/z_05_raport_z.png)

Odoo completează **Total calculat (POS)** și defalcarea pe cote de TVA și pe tipuri de plată. Retururile nu se emit pe casa de marcat, deci apar separat, la **Retururi (în afara aparatului)**.

## 2. Treceți cifrele casei de marcat

- Completați **Total declarat (raport Z)** ⑤ cu totalul de pe raportul tipărit.
- În fila **Defalcare pe tipuri de plată**, completați suma declarată pentru fiecare tip ⑥.
- În fila **Defalcare pe cote TVA**, comparați totalurile cu cele de pe raportul tipărit.

## 3. Reconciliați

- Apăsați **Reconciliază** ⑦.

Starea devine **Reconciliat** când sumele se potrivesc și **Diferențe** în caz contrar.

- Lămuriți diferențele, apoi apăsați **Închide**.

## 4. Importați jurnalul electronic al casei

Folosiți acest pas dacă aveți exportul casei de marcat, ca arhivă `.zip` sau fișier `.p7b`. Jurnalul compară bon cu bon.

- Deschideți **Punct de vânzare → Fiscalizare AMEF → Jurnale electronice AMEF** și apăsați **Nou(ă)**.
- Alegeți **Punct de lucru** și completați **Perioadă de la** și **Perioadă până la**.
- Încărcați fișierul la **Arhivă (.zip sau .p7b)** și apăsați **Importă arhiva**.
- Deschideți **Punct de vânzare → Fiscalizare AMEF → Discrepanțe bonuri fiscale** și lămuriți fiecare rând.

| Stare | Ce înseamnă |
|---|---|
| **Reconciliat** | Bonul este în casă și în Odoo, cu aceleași sume. |
| **Sumă diferită** sau **TVA diferit** | Bonul există în ambele, dar cifrele diferă. |
| **Lipsă în Odoo** | Bonul este în casă, dar nu are comandă în Odoo. Anunțați contabilul. |
| **Lipsă în arhiva fiscală** | Comanda este în Odoo, dar bonul nu este în exportul casei. Anunțați contabilul. |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Totalul diferă cu suma unei singure vânzări | Căutați comanda fără bon sau bonul emis de două ori. |
| Totalul se potrivește, dar plățile nu | Verificați metoda de plată a comenzilor și **Cod ECR** de pe metode. |
| Casa de marcat a fost defectă o parte din zi | Vânzările din registrul special nu apar pe raportul Z. Notați-le ca diferență explicată. |
| Numai o cotă de TVA diferă | Verificați **Cod ECR** pe taxă și programarea casei. |
| Fișierele sunt de la altă casă | Alegeți punctul de vânzare cu NUI-ul casei respective. |

## Articole conexe

- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Rapoartele punctului de vânzare](rapoarte-pos.md)

**Proces:** PS010
