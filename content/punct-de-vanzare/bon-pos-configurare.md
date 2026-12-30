# Bon fiscal din punctul de vânzare: configurare

Configurarea se face o singură dată pentru fiecare punct de vânzare. Este treaba administratorului, nu a casierului.

## Înainte de a începe

- Aflați modelul casei de marcat și programul cu care primește bonurile.
- Cereți service-ului tipurile de plată și cotele de TVA programate pe aparat.

## 1. Configurați casa de marcat

- Deschideți **Punct de vânzare → Configurare → Setări** și alegeți punctul de vânzare.
- În secțiunea **Casa de marcat**, alegeți **Driver** și **Transport ECR**.
- Completați **Prefix fișier** și **Extensie fișier**, după programul casei.

![Secțiunea Casa de marcat din setări, cu driverul, extensia și transportul](images/bon_00_casa_de_marcat.png)

| Transport ECR | Cum ajunge bonul la casă |
|---|---|
| **Fișier (descărcare .prn/.inp)** | Browserul descarcă fișierul, iar programul casei îl preia. |
| **Terrabit Connect (agent local)** | Un agent de pe calculator tipărește bonul. Agentul este în fază pilot și îl instalează doar Terrabit. |
| **DxPrint (driver local)** | Driverul DxPrint, pentru casele Datecs și Daisy, primește bonul. |

## 2. Alegeți ce se trimite și ce se tipărește

- Bifați **Intrare/Ieșire numerar la ECR** pentru a trimite la casă numerarul de deschidere și mișcările de numerar.
- Bifați **Forțează total = Preț \* Cantitate** dacă totalul din Odoo diferă de cel de pe casă cu câțiva bani.
- Bifați **Tipărește numărul comenzii ca cod de bare** pentru a regăsi comanda prin scanare.
- Bifați **Tipărește codul intern al produsului** dacă depozitul eliberează marfa după cod.
- Apăsați **Salvează**.

## 3. Completați codul pe metodele de plată

- Deschideți **Punct de vânzare → Configurare → Metode de plată** și fiecare metodă.
- Completați **Cod ECR** cu codurile primite de la service. Codurile diferă de la o casă la alta.
- Verificați **Tip de plată AMEF**, folosit la raportul Z.

Un cod greșit strică defalcarea pe plăți din raportul Z.

![Metoda de plată Card cu jurnalul, codul ECR și tipul de plată AMEF Card](images/bon_00_metoda_plata.png)

## 4. Verificați cu un bon

- Redeschideți sesiunea, ca setările noi să ajungă în punctul de vânzare.
- Vindeți un produs și verificați pe bon denumirea, cota de TVA și tipul plății.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Bonul iese pe altă cotă de TVA | Verificați **Cod ECR** pe taxă și programarea casei. |
| Denumirile lungi nu încap pe bon | Bifați **Trunchiere nume lung produse** și stabiliți lungimea. |
| Instruire fără aparat | Cereți administratorului un punct de vânzare separat, în simulare. |

**Atenție:** nimic tipărit în simulare nu este bon fiscal. Nu lăsați în simulare punctele de vânzare ale magazinului.
