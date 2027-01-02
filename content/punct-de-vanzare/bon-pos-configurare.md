# Bon fiscal din punctul de vânzare: configurare

Pentru ca vânzările din Odoo să iasă pe bon fiscal, casa de marcat se leagă o singură dată de punctul de vânzare. Configurarea o face administratorul, împreună cu service-ul casei de marcat.

## Înainte de a începe

- Aflați modelul casei de marcat și programul prin care primește bonurile de la calculator.
- Cereți service-ului codurile tipurilor de plată și pozițiile cotelor de TVA programate pe aparat.
- Aflați seria fiscală și numărul unic de identificare (NUI) al aparatului, deoarece ele apar în evidența fiscală din Odoo.

## 1. Configurați casa de marcat

- Deschideți **Punct de vânzare → Configurare → Setări** și alegeți punctul de vânzare pe care îl configurați.
- În secțiunea **Casa de marcat**, alegeți la **Driver** ① programul casei, iar la **Transport ECR** ② modul în care bonul ajunge la ea.
- Completați **Prefix fișier** ③ și **Extensie fișier** ④ așa cum le cere programul casei, altfel el nu recunoaște fișierele.

![Secțiunea Casa de marcat din setări, cu driverul, transportul și numele fișierului](images/bon_00_casa_de_marcat.png)

| Transport ECR | Cum ajunge bonul la casa de marcat |
|---|---|
| **Fișier (descărcare .prn/.inp)** | Browserul descarcă fișierul bonului, iar programul casei îl preia și îl tipărește. |
| **Terrabit Connect (agent local)** | Un program instalat de Terrabit pe calculator trimite bonul direct la aparat. Este în fază pilot. |
| **DxPrint (driver local)** | Driverul DxPrint primește bonul, la casele Datecs și Daisy. |

La transportul prin fișier, casa nu trimite răspuns în Odoo, deci casierul verifică singur că bonul a ieșit.

## 2. Alegeți ce se trimite și ce se tipărește

Opțiunile din aceeași secțiune adaptează bonul la modul de lucru al magazinului. Porniți numai opțiunile de care aveți nevoie:

- **Intrare/Ieșire numerar la ECR** ⑤ trimite la casa de marcat numerarul de deschidere și sumele puse sau scoase din sertar.
- **Forțează total = Preț \* Cantitate** corectează diferențele de câțiva bani dintre totalul din Odoo și cel de pe bon.
- **Tipărește numărul comenzii ca cod de bare** vă ajută să regăsiți comanda prin scanarea bonului.
- **Tipărește codul intern al produsului** este utilă când depozitul eliberează marfa după codul de pe bon.

## 3. Porniți evidența fiscală

Evidența fiscală păstrează pe fiecare comandă starea și numărul bonului. Cu ea pornită, casa nu se închide cât timp o comandă are o eroare de fiscalizare nerezolvată.

- În secțiunea **Conformitate fiscală RO (AMEF)**, bifați **Fiscalizare AMEF obligatorie** ①.
- Completați **Serie aparat fiscal (AMEF)** ② și **NUI aparat fiscal (AMEF)** ③ cu datele aparatului legat la această casă.
- Apăsați **Salvează** pentru a păstra setările.

![Secțiunea Conformitate fiscală RO cu bifa de obligativitate, seria și NUI-ul aparatului](images/z_00_setari_amef.png)

## 4. Legați cotele de TVA de casa de marcat

Casa de marcat recunoaște cotele de TVA după poziția pe care sunt programate. Aceeași poziție trebuie trecută pe taxa din Odoo.

- Deschideți **Contabilitate → Configurare → Taxe** și alegeți pe rând fiecare taxă de vânzare folosită la casă.
- Completați **Cod ECR** cu poziția cotei programate pe aparat, nu cu litera tipărită pe bon.
- Folosiți o poziție separată pentru garanția SGR și alta pentru taxarea inversă, ca sumele să nu se amestece pe raportul Z.

:::{important}
Aceeași poziție poate avea altă literă pe alt model de casă de marcat. Dacă aveți mai multe aparate, verificați raportul de programare al fiecăruia.
:::

## 5. Completați codul pe metodele de plată

- Deschideți **Punct de vânzare → Configurare → Metode de plată** și alegeți pe rând fiecare metodă folosită la casă.
- Completați **Cod ECR** cu codul primit de la service și verificați că **Tip de plată AMEF** corespunde metodei.

Un cod greșit trece banii la alt tip de plată și strică defalcarea din raportul Z. Crearea metodelor este descrisă în [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md).

## 6. Verificați cu un bon

- Închideți și redeschideți casa, deoarece setările noi ajung la ea numai la deschidere.
- Faceți prima vânzare reală împreună cu service-ul, ca să puteți corecta imediat programarea aparatului.
- Verificați pe bonul tipărit denumirea produsului, cota de TVA, totalul și tipul plății.
- La sfârșitul zilei, comparați raportul Z cu vânzările din Odoo, pe cote de TVA și pe tipuri de plată.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul iese pe altă cotă de TVA | Comparați **Cod ECR** de pe taxă cu raportul de programare al casei de marcat și corectați codul. |
| Denumirile lungi nu încap pe bon | Bifați **Trunchiere nume lung produse** și stabiliți lungimea acceptată de aparat. |
| Codul fiscal al clientului trebuie să apară pe bon | Bifați **Tipărește codul fiscal al clientului pe bon**. Opțiunea se aplică numai bonurilor fără factură. |
| Instruiți casieri fără aparat | Cereți administratorului un punct de vânzare separat, în simulare. Ce se tipărește în simulare nu este bon fiscal, deci nu folosiți simularea la casele magazinului. |
| Magazinul are două case de marcat | Configurați separat fiecare punct de vânzare, cu seria și NUI-ul aparatului legat la el. |

## Articole conexe

- [Configurarea punctului de vânzare și a metodelor de plată](configurare-pos.md)
- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)

**Proces:** PS003
