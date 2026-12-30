# Închiderea casei: raportul Z în Odoo

Raportul Z din Odoo compară totalurile de pe casa de marcat cu comenzile din sesiune. Jurnalul electronic exportat din casă compară apoi bon cu bon.

**Atenție:** raportul Z din Odoo este doar o comparație. Vânzările sunt deja înregistrate la închiderea sesiunii. Nu le mai înregistrați o dată după raportul Z.

Retururile nu apar pe raportul Z al casei.

## Înainte de a începe

- Sesiunea este închisă.
- Aveți raportul Z tipărit de casă.

## 1. Creați raportul Z

- Deschideți **Punct de vânzare → Fiscalizare AMEF → Rapoarte Z** și apăsați **Nou(ă)**.
- Alegeți **Punct de lucru** și **Sesiune POS**, apoi completați **Număr raport Z (AMEF)**.
- Apăsați **Calculează din sesiune**.

Odoo completează **Bonuri**, **Total calculat (POS)** și defalcarea pe cote de TVA și pe tipuri de plată.

## 2. Treceți cifrele casei

- Completați **Total declarat (raport Z)** cu totalul de pe raportul casei.
- În fila **Defalcare pe tipuri de plată**, completați suma declarată pentru fiecare tip.

![Raportul Z cu totalul calculat, totalul declarat și sumele pe numerar și card](images/z_05_raport_z.png)

## 3. Reconciliați și închideți raportul

- Apăsați **Reconciliază**.

Starea devine **Reconciliat** când sumele se potrivesc și **Diferențe** în caz contrar.

- Lămuriți diferențele, apoi apăsați **Închide**.

## 4. Importați jurnalul electronic al casei

Folosiți acest pas dacă aveți exportul casei de marcat, ca arhivă `.zip` sau fișier `.p7b`.

- Deschideți **Punct de vânzare → Fiscalizare AMEF → Jurnale electronice AMEF** și apăsați **Nou(ă)**.
- Alegeți **Punct de lucru** și completați **Perioadă de la** și **Perioadă până la**.
- Încărcați fișierul la **Arhivă (.zip sau .p7b)** și apăsați **Importă arhiva**.

Odoo citește bonurile, le potrivește cu comenzile și actualizează raportul Z al zilei cu cifrele casei.

![Jurnalul electronic importat, cu două bonuri reconciliate și unul lipsă](images/z_06_jurnal_casa.png)

- Deschideți butonul **Discrepanțe** și lămuriți fiecare rând.

| Stare | Ce înseamnă |
|---|---|
| **Reconciliat** | Bonul este în casă și în Odoo, cu aceleași sume. |
| **Sumă diferită** sau **TVA diferit** | Bonul există în ambele, dar cifrele diferă. |
| **Lipsă în Odoo** | Bonul este în casă, dar nu are comandă în Odoo. Anunțați contabilul: vânzarea lipsește din contabilitate. |
| **Lipsă în arhiva fiscală** | Comanda este în Odoo, dar bonul nu este în exportul casei. Anunțați contabilul: vânzarea poate să nu aibă bon fiscal. |

**Atenție:** importul actualizează și un raport Z deja închis. După import, verificați din nou starea raportului.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Fișierele sunt de la altă casă | Alegeți punctul de vânzare cu NUI-ul casei respective. |
| Arhiva are fișiere de la mai multe case | Importați fiecare casă separat. |
| Totaluri de TVA pe casă de marcat | Deschideți **Fiscalizare AMEF → Vânzări TVA pe casă de marcat**. |
