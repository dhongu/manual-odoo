# Contabilizarea salariilor

La validarea fluturașului, Odoo creează nota contabilă a salariilor. Verificați conturile și postați nota.

## Înainte de a începe

- Firma folosește planul de conturi românesc.
- Fluturașii lunii sunt calculați. Vedeți [Calculul salariilor](calcul-salarii.md).
- Pentru modificarea conturilor, aveți dreptul de **Administrator** la **Stat de plată**.

## 1. Verificați conturile regulilor salariale

- Deschideți **Stat de plată → Configurare → Salariu → Reguli**.
- Din butonul de coloane, afișați **Cont de Debit** și **Cont de Credit**.

Conturile sunt completate implicit pe reguli. Regulile de calcul, de exemplu deducerea personală, nu au conturi.

![Lista regulilor salariale cu coloanele Cont de Debit și Cont de Credit; butonul de coloane este încadrat](images/ctb_01_reguli_conturi.png)

La rețineri, lista arată 421 la **Cont de Credit**. Suma regulii este negativă, deci în notă Odoo inversează părțile.

| Ce se înregistrează | Debit | Credit |
|---|---|---|
| Salariul brut | 641 | 421 |
| CAS, CASS, impozit reținute | 421 | 43151, 43161, 4441 |
| Contribuția asiguratorie pentru muncă | 646 sau 6461 | 4361 |
| Tichete de masă | 6422 | 5328 |
| Indemnizația din FNUASS | 4382 | 423 |
| Contribuțiile și impozitul ei | 423 | 43151, 43161, 4441 |
| Popriri și rețineri pentru terți | 421 | 4271 |

## 2. Modificați un cont, dacă este nevoie

- Deschideți regula și pagina **Contabilitate**.
- Completați **Cont de Debit** sau **Cont de Credit**, apoi salvați.

Odoo păstrează conturile schimbate de dumneavoastră. Bifa **Setează angajatul pe linia contabilă** pune angajatul ca partener pe linie.

![Regula CAS, pagina Contabilitate, cu cele două conturi încadrate](images/ctb_02_regula_cas.png)

## 3. Deschideți nota din fluturaș

- Validați fluturașul sau lotul de plată.
- Pe fluturaș, apăsați **Înregistrare de jurnal**.

![Fluturaș validat, cu butonul Înregistrare de jurnal încadrat](images/ctb_03_fluturas_validat.png)

Nota este în jurnalul **Salarii**, cu data ultimei zile a lunii și în starea **Ciornă**.

## 4. Verificați și postați nota

- Comparați pe fiecare linie contul, partenerul și suma cu fluturașul.
- Verificați că totalul debit este egal cu totalul credit.
- Apăsați **Postează**.

![Nota în ciornă, cu butonul Postează încadrat](images/ctb_04_nota_ciorna.png)

Fiecare fluturaș are nota lui. Repetați verificarea pentru fiecare angajat.

Pentru Ana Marin, soldul contului 421 este 8.800 − 2.200 − 975 − 657 = 4.968 lei, adică netul de pe fluturaș. Tichetele și contribuția asiguratorie pentru muncă nu au partener.

![Nota postată, cu cheltuielile cu salariile, tichetele și contribuția pentru muncă încadrate](images/ctb_05_nota_postata.png)

## Ce rămâne de înregistrat manual

- Plata netului: 421 = 5121, iar partea din FNUASS 423 = 5121.
- Plata contribuțiilor și a impozitului: 4315, 4316, 436 și 444 = 5121, până la 25 a lunii următoare.
- Achiziția tichetelor: 5328 = 401.
- Recuperarea de la casa de asigurări de sănătate: 5121 = 4382.

Pentru salariați, contul corect este 6461. Dacă lipsește din plan, creați-l și schimbați regula.

Cereți contabilului să verifice conturile înainte de prima lună folosită.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La validare nu apare nicio notă | Verificați planul de conturi și conturile de pe reguli. |
| Contribuția pentru muncă apare pe 646 | Creați contul 6461 și schimbați regula. |
| Liniile nu au partener | Verificați în configurare opțiunea de comasare a liniilor pe lot. |
