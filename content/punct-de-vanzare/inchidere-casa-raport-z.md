# Închiderea casei: raportul Z în Odoo

Raportul Z din Odoo compară totalurile tipărite de casa de marcat cu vânzările din punctul de vânzare. Cu el găsiți repede bonurile lipsă, bonurile emise de două ori și plățile trecute pe altă metodă.

:::{warning}
Raportul este doar o comparație. Vânzările sunt înregistrate în contabilitate la închiderea casei sau prin nota zilnică, deci nu le mai înregistrați după raportul Z. Documentul contabil rămâne raportul Z tipărit.
:::

## Înainte de a începe

- Casa este închisă în Odoo (vedeți [Închiderea casei și raportul Z](inchidere-casa.md)).
- Aveți la îndemână raportul Z tipărit de casa de marcat.

## 1. Creați raportul

- Deschideți **Punct de vânzare → Fiscalizare AMEF → Rapoarte Z** și apăsați **Nou(ă)**.
- Alegeți **Punct de lucru** ① și **Sesiune POS** ②, adică ziua de lucru pe care o verificați.
- Completați **Număr raport Z (AMEF)** ③ cu numărul de pe raportul tipărit.
- Apăsați **Calculează din sesiune** ④ pentru a aduce vânzările din Odoo.

![Raportul Z cu sesiunea, numărul, totalul declarat și sumele pe tipuri de plată](images/z_05_raport_z.png)

Odoo completează **Total calculat (POS)** și îl defalcă pe cote de TVA și pe tipuri de plată. Retururile nu se emit pe casa de marcat, de aceea apar separat, la **Retururi (în afara aparatului)**.

## 2. Treceți cifrele casei de marcat

- Completați **Total declarat (raport Z)** ⑤ cu totalul de pe raportul tipărit.
- În fila **Defalcare pe tipuri de plată**, completați suma declarată pentru fiecare tip ⑥.
- În fila **Defalcare pe cote TVA**, comparați totalurile calculate cu cele de pe raportul tipărit.

## 3. Reconciliați

- Apăsați **Reconciliază** ⑦ pentru a compara cele două seturi de cifre.

Starea devine **Reconciliat** când sumele se potrivesc și **Diferențe** în caz contrar. O diferență nu schimbă vânzările, dar trebuie explicată.

- Căutați cauza diferențelor, cu ajutorul tabelului de la sfârșitul articolului, apoi apăsați **Închide**.

## 4. Importați jurnalul electronic al casei

Jurnalul electronic compară bon cu bon, nu doar totalurile zilei. Folosiți acest pas dacă aveți exportul casei de marcat, ca arhivă `.zip` sau fișier `.p7b`.

- Deschideți **Punct de vânzare → Fiscalizare AMEF → Jurnale electronice AMEF** și apăsați **Nou(ă)** ①.
- Alegeți **Punct de lucru** ②, apoi completați **Perioadă de la** și **Perioadă până la** ③ cu intervalul exportului.
- Încărcați fișierul la **Arhivă (.zip sau .p7b)** ④ și apăsați **Importă arhiva** ⑤.

Odoo potrivește bonurile cu comenzile și trece cifrele casei de marcat pe raportul Z al zilei.

![Jurnalul electronic importat, cu două bonuri reconciliate și unul lipsă](images/z_06_jurnal_casa.png)

- Apăsați **Discrepanțe** ⑥ și lămuriți fiecare rând, după starea lui.

| Stare | Ce înseamnă |
|---|---|
| **Reconciliat** | Bonul este în casa de marcat și în Odoo, cu aceleași sume. |
| **Sumă diferită** sau **TVA diferit** | Bonul există în ambele, dar cifrele diferă. |
| **Lipsă în Odoo** | Bonul este în casa de marcat, dar nu are comandă în Odoo. Anunțați contabilul. |
| **Lipsă în arhiva fiscală** | Comanda este în Odoo, dar bonul nu este în exportul casei de marcat. Anunțați contabilul. |

:::{important}
Importul actualizează și un raport Z deja închis. După import, verificați din nou starea raportului.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Totalul diferă cu suma unei singure vânzări | Căutați comanda care nu are bon sau bonul care a fost emis de două ori. |
| Totalul se potrivește, dar plățile nu | Verificați metoda de plată a comenzilor și **Cod ECR** de pe fiecare metodă. |
| Casa de marcat a fost defectă o parte din zi | Vânzările din registrul special nu apar pe raportul Z. Notați-le ca diferență explicată. |
| Numai o cotă de TVA diferă | Verificați **Cod ECR** de pe taxă și programarea casei de marcat. |
| Arhiva are fișiere de la mai multe case | Importați separat fișierele fiecărei case de marcat. |
| Fișierele sunt de la altă casă de marcat | Alegeți punctul de vânzare care are NUI-ul acelui aparat. |

## Articole conexe

- [Închiderea casei și raportul Z](inchidere-casa.md)
- [Rapoartele punctului de vânzare](rapoarte-pos.md)

**Proces:** PS010
