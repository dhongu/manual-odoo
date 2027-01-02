# Tabloul de bord al vânzărilor

Tabloul arată într-un singur ecran ce aveți de făcut acum și cum a mers perioada aleasă. Este pentru agentul și managerul de vânzări.

Spre deosebire de rapoartele standard Odoo din **Vânzări → Raportare**, care analizează date, acest ecran numără lucrurile de urmărit și deschide lista lor. Pentru analiza pe ani, județ sau furnizor, vedeți articolul [Analiza vânzărilor și a facturilor](analiza-vanzarilor-si-facturilor.md).

:::{warning}
Cifrele sunt indicatori de lucru. Nu le folosiți ca cifre contabile.
:::

## Înainte de a începe

- Aveți nevoie de un rol în **Vânzări**.
- Pentru **Echipa mea**, fiți membru sau lider al unei echipe de vânzări.
- Cardurile de colete apar doar dacă este instalată urmărirea stării livrărilor.
- Cardurile de retur apar doar dacă sunt instalate retururile și aveți drepturi în **Retururi și garanții**.

| Rol în **Vânzări** | Butoane disponibile | Sume |
|---|---|---|
| **Utilizator: Numai documente proprii** | **Vânzările mele**, **Echipa mea** | Nu |
| **Utilizator: Toate documentele** | Plus **Toată firma** | Nu |
| **Administrator** | Toate trei | Da |

## 1. Deschideți tabloul

- Deschideți **Vânzări → Tablou de bord**.
- Alegeți **Vânzările mele**, **Echipa mea** sau **Toată firma**.
- La **Rezultate**, alegeți **7 zile**, **30 zile**, **90 zile** sau **365 zile**.

Odoo pornește cu **Vânzările mele** și **30 zile**. „Firma” înseamnă companiile selectate în selectorul de companii, nu doar una.

![Tabloul de bord al vânzărilor, pe toată firma, cu cardurile De făcut acum și rezultatele pe 30 de zile](images/tbv_01_bord_vanzari.png)

## 2. Citiți „De făcut acum”

Aceste carduri numără starea de acum. Butoanele de perioadă nu le schimbă.

Sub cifră, managerul vede la unele carduri valoarea fără TVA a comenzilor întregi, în moneda companiei curente. Odoo convertește alte monede la cursul de azi.

| Card | Ce numără | Valoare sub cifră |
|---|---|---|
| **Oferte deschise** | Oferte în ciornă sau trimise, de orice vechime | Da |
| **Oferte expirate** | Oferte deschise cu data de expirare înainte de azi | Da |
| **Oferte de urmărit** | Oferte trimise, cu data ofertei mai veche de 7 zile, neexpirate | Da |
| **Comenzi de livrat** | Comenzi confirmate cu livrare începută sau neîncepută, încă incompletă | Da |
| **Livrări întârziate** | Comenzi de livrat cu o livrare neefectuată, planificată înainte de azi | Da |
| **Comenzi de facturat** | Comenzi confirmate cu cantități de facturat | Da, toată comanda, nu doar restul de facturat |

**Oferte de urmărit** numără de la data ofertei, nu de la data trimiterii. **Livrări întârziate** numără comenzi, nu transferuri.

Cardurile se suprapun, deci nu le adunați. O comandă întârziată apare și la **Comenzi de livrat**.

### Carduri de colete

Apar doar cu funcțiile de livrare. Ele numără transferuri de ieșire ale comenzilor, create în ultimele 60 de zile, fără cele anulate. Nu au valori.

| Card | Ce numără |
|---|---|
| **Colete de pregătit** | Livrări pregătite în depozit, cu transportator și fără AWB |
| **De ridicat de curier** | Colete în starea **Avizat** (AWB generat, nepreluate) |
| **Colete în curs de livrare** | Colete **În tranzit**, **În depozit curier** sau **În livrare** |

Un transfer poate fi **Efectuat** în depozit, dar coletul să nu fie încă preluat de curier.

### Carduri de retur

Apar doar cu funcțiile de retur. Ele numără cereri, de orice vechime, fără valori.

| Card | Ce numără |
|---|---|
| **Retururi de aprobat** | Cereri de retur și de garanție în starea **Trimis** |
| **Retururi în curs** | Cereri **Aprobat**, **Așteptăm coletul**, **Primit** sau **Verificat** |

## 3. Citiți „Rezultate”

Perioada înseamnă ultimele 7, 30, 90 sau 365 de zile până acum. Fiecare card compară cu perioada anterioară de aceeași lungime și arată o linie de evoluție.

| Card | Ce numără | După ce dată | TVA |
|---|---|---|---|
| **Oferte emise** | Toate ofertele și comenzile create, inclusiv anulate | Data creării | Număr |
| **Comenzi confirmate** | Comenzi în starea confirmată | Data comenzii | Număr |
| **Vânzări, fără TVA** (manager) | Valoarea comenzilor confirmate, convertită la cursul de azi | Data comenzii | Fără |
| **Rată de conversie** | Ce pondere din ofertele create în perioadă sunt azi comenzi | Data creării | Procent |
| **Facturat, fără TVA** (manager) | Facturi client validate legate de comenzi, minus notele de credit | Data facturii | Fără |
| **Cereri de retur** (retururi) | Cereri primite, fără **Ciornă** și **Anulat** | Data cererii | Număr |

**Facturat, fără TVA** ia valoarea întreagă a unei facturi care are cel puțin o linie din comandă. Facturile fără comandă nu intră.

Valoarea este în moneda companiei, la cursul din factură. Cu mai multe companii cu monede diferite, Odoo convertește la cursul de azi.

La **Vânzările mele**, cardul ia facturile la care sunteți agentul de vânzări.

Schimbarea procentuală lipsește când perioada anterioară este zero. La **Rată de conversie**, diferența apare în puncte procentuale (pp).

## 4. Deschideți lista unui card

- Apăsați cardul.
- Deschideți documentul dorit din listă.
- Reveniți prin **Tablou de bord vânzări**, din bara de navigare.

Lista conține înregistrările numărate, cu aceeași vizibilitate și perioadă. Totalul din listă poate fi cu TVA, deci nu îl comparați direct cu cardul.

![Lista deschisă din cardul Oferte de urmărit, cu trei oferte trimise](images/tbv_02_oferte_de_urmarit.png)

![Lista deschisă din cardul Vânzări, fără TVA, cu comenzile perioadei și totalul cu TVA](images/tbv_05_vanzari_perioada.png)

![Lista deschisă din cardul De ridicat de curier, cu două livrări cu AWB generat](images/tbv_03_colete_de_ridicat.png)

![Lista deschisă din cardul Retururi de aprobat, cu două cereri în starea Trimis](images/tbv_04_retururi_de_aprobat.png)

## 5. Ce vede un agent de vânzări

Fără rolul **Administrator**, tabloul arată doar numere. Cardurile **Vânzări, fără TVA** și **Facturat, fără TVA** lipsesc.

Cu **Numai documente proprii**, **Echipa mea** nu arată documentele colegilor, ci doar pe cele pe care aveți voie să le vedeți. Un drept suplimentar, de exemplu în **Inventar**, poate lărgi ce vedeți.

![Tabloul de bord văzut de un agent: doar numere, cu Vânzările mele și Echipa mea](images/tbv_06_bord_agent.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Lipsește **Echipa mea** | Adăugați utilizatorul într-o echipă de vânzări. |
| Lipsesc sumele | Comportamentul este normal fără rolul **Administrator** în **Vânzări**. |
| Lipsesc cardurile de colete sau de retur | Cereți administratorului să verifice modulele instalate și drepturile. |
| Un colet mai vechi de 60 de zile nu apare | Administratorul poate mări numărul de zile. |
| Vreți alt prag pentru **Oferte de urmărit** | Administratorul poate schimba numărul de zile. |
| Un card arată altă valoare decât raportul | Verificați perioada, data folosită, TVA și companiile selectate. |

Tabloul nu modifică documente și nu generează note contabile.
