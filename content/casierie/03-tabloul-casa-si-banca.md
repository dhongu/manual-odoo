# Tabloul Casă și bancă și alertele de trezorerie

Tabloul **Casă și bancă** afișează pe un singur ecran soldul fiecărei case și al fiecărui cont bancar. Odoo creează în plus două alerte zilnice pentru responsabilul de trezorerie.

Tabloul doar citește contabilitatea, deci nu creează și nu modifică note contabile.

## Înainte de a începe

- Verificați că aveți cel puțin dreptul de citire în aplicația **Contabilitate**. Fără acest drept, Odoo nu afișează meniul **Casă și bancă**.
- Verificați că fiecare jurnal de casă și de bancă are un cont implicit, deoarece tabloul afișează doar aceste jurnale.

## 1. Configurați alertele

- În aplicația **Contabilitate**, deschideți meniul **Configurare → Setări** și găsiți secțiunea **Casierie și bancă (RO)**.
- În grupul **Alertă tranzacții nereconciliate**, introduceți numărul de zile. Valoarea implicită este 7, iar valoarea 0 oprește alerta.
- Selectați utilizatorul în câmpul **Responsabil trezorerie** și salvați.

:::{important}
Dacă nu selectați responsabilul, Odoo nu creează nicio alertă.
:::

![Secțiunea Casierie și bancă (RO) din setări, cu numărul de zile, responsabilul de trezorerie și plafoanele](images/cb_01_setari.png)

## 2. Citiți alertele

Odoo verifică zilnic jurnalele și creează o activitate pentru responsabilul de trezorerie:

| Jurnal | Când apare alerta | Ce conține |
|---|---|---|
| de bancă | există tranzacții din extras nereconciliate, mai vechi decât numărul de zile setat | numărul tranzacțiilor și suma lor |
| de casă | soldul casei depășește 50.000 lei | soldul și obligația de a depune excedentul la bancă |

Găsiți activitatea pe formularul jurnalului, în lista de activități a responsabilului și pe tabloul de bord al aplicației **Contabilitate**.

Odoo actualizează zilnic aceeași activitate și nu creează una nouă. După ce reconciliați tranzacțiile, Odoo marchează activitatea ca efectuată.

Alerta de sold este informativă, deci Odoo nu blochează încasările în numerar peste plafonul casei.

![Activitatea de alertă de pe un jurnal de bancă, cu numărul și suma tranzacțiilor nereconciliate](images/cb_06_activitate_jurnal.png)

## 3. Deschideți tabloul

- În aplicația **Contabilitate**, deschideți meniul **Contabilitate → Casă și bancă**.

Odoo afișează două secțiuni, **Casierii** și **Conturi bancare**, cu câte un card pentru fiecare jurnal.

- Selectați perioada cu butoanele **Azi**, **Săptămâna aceasta**, **Luna aceasta** sau **Anul acesta**. Perioada implicită este luna curentă.

![Tabloul Casă și bancă, cu o casierie peste plafon și un cont bancar cu tranzacții nereconciliate](images/cb_07_tablou_casa_banca.png)

## 4. Citiți un card

| Element | Ce arată |
|---|---|
| Soldul, cu cifre mari | soldul contabil al contului la data de azi, din notele contabile confirmate |
| **Încasări** și **Plăți** | totalul intrărilor și al ieșirilor din perioada selectată |
| Graficul din dreapta sus | soldul de la sfârșitul fiecăreia dintre ultimele 30 de zile |
| Soldul în valută | la conturile în valută, soldul în moneda contului |
| Bara plafonului, la casierii | verde sub plafonul casei, roșie peste plafon, cu mesajul „Peste plafonul de casă de” |
| **Nereconciliate**, la conturi bancare | numărul tranzacțiilor nereconciliate și, în paranteză, câte sunt întârziate |

Perioada selectată schimbă doar **Încasări** și **Plăți**. Soldul rămâne cel de la data curentă.

## 5. Verificați soldurile

- Verificați că soldul fiecărei casierii este egal cu soldul contului ei din balanță, la aceeași dată.
- Dacă o casierie are bara roșie, depuneți excedentul la bancă în două zile lucrătoare.
- Sumele pentru salarii și alte plăți către persoane fizice pot depăși plafonul timp de trei zile lucrătoare.
- Dacă un cont bancar are tranzacții întârziate, reconciliați tranzacțiile.

Tabloul afișează soldul contabil, nu soldul din extrasul băncii. O diferență între cele două arată tranzacții nereconciliate sau operațiuni neînregistrate.

## 6. Deschideți detaliile

- Apăsați **Mișcări** pe card pentru a deschide notele contabile confirmate ale contului, din perioada selectată.
- Apăsați **Reconciliază** pe cardul unui cont bancar pentru a deschide reconcilierea bancară a jurnalului.

Butonul **Reconciliază** apare doar la conturile bancare care au tranzacții nereconciliate.

## Cazuri speciale

| Ce vedeți | Cauza | Ce faceți |
|---|---|---|
| O plată în numerar confirmată lipsește de pe tablou | Tabloul arată contul casei, iar plata nu este încă înregistrată în registrul de casă | Înregistrați operațiunea în registrul de casă și reconciliați-o cu plata |
| Un jurnal lipsește de pe tablou | Jurnalul nu are cont implicit sau aparține altei companii | Selectați contul implicit pe jurnal sau selectați compania |
| Alerta de sold apare, dar casa pare mică | Operațiuni de casă sunt neconfirmate sau au data greșită | Verificați soldul în raportul **Registru de casă** |
| Odoo nu creează alerte | Lipsește responsabilul de trezorerie sau numărul de zile este 0 | Completați setările din pasul 1 |
