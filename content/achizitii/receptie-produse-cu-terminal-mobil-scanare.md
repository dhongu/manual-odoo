# Recepție produse cu terminal mobil (scanare)

Acest articol descrie recepția unei comenzi de achiziție cu un terminal mobil care citește coduri de bare. Gestionarul scanează produsele, iar Odoo numără cantitățile.

Fluxul folosește aplicațiile **Achiziții**, **Cod de bare** și **Facturare** (sau **Contabilitate**). Aplicația **Cod de bare** apare numai dacă este instalată la dumneavoastră.

## Înainte de a începe

- Fiecare produs are completat câmpul **Cod de bare** din fișă.
- La produsele cu variante, fiecare variantă are propriul **Cod de bare**, completat în fișa variantei.
- Terminalul este conectat la Odoo și scanerul trimite **Enter** după fiecare cod.

![Fișa produsului cu câmpul Cod de bare completat](images/ac008_01_cod_de_bare_produs.png)

![Fișa variantei albe, cu propriul cod de bare](images/ac008_02_cod_de_bare_varianta.png)

## 1. Creați sau găsiți comanda de achiziție

- Deschideți **Achiziții → Comenzi → Comenzi de achiziție** și deschideți comanda, sau creați una nouă.
- La o comandă nouă, completați furnizorul și produsele. Câmpul produsului caută și după codul de bare.
- Apăsați **Confirmă comanda**.

Odoo creează automat recepția.

## 2. Deschideți recepția

- Pe comandă, apăsați butonul inteligent **Recepție**.

![Comanda confirmată, cu butonul inteligent Recepție](images/ac008_03_comanda_cu_receptie.png)

## 3. Porniți scanarea

- Pe recepție, apăsați **Cod de bare**.

![Recepția pregătită, cu butonul Cod de bare](images/ac008_04_butonul_cod_de_bare.png)

## 4. Scanați produsele

- Scanați codul fiecărei bucăți primite.

Fiecare scanare adaugă o bucată la linia produsului, de exemplu **1/3**. Butoanele **+1** și **-1** corectează cantitatea. Butonul cu numărul rămas, de exemplu **+2**, completează linia.

![Ecranul de scanare după prima bucată, cu cantitatea și butoanele de corecție](images/ac008_05_terminal_scanare.png)

Când toate cantitățile sunt complete, liniile devin verzi.

## 5. Validați recepția

:::{warning}
Dacă nu ați scanat nicio bucată, **Validează** primește toate cantitățile comandate. Numărați întâi marfa prin scanare.
:::

- Verificați cantitățile.
- Apăsați **Validează**.

![Ambele linii complete și butonul Validează](images/ac008_06_terminal_complet.png)

Recepția trece în starea **Efectuat**.

![Recepția în starea Efectuat](images/ac008_07_receptie_efectuata.png)

## 6. Tipăriți NIR-ul, dacă este necesar

NIR-ul este obligatoriu, de exemplu, când:

- cantitățile diferă de document;
- marfa vine fără documente;
- gestiunea se ține la preț de vânzare.

În celelalte cazuri, întrebați contabilul. NIR-ul apare numai dacă rapoartele românești de stoc sunt instalate.

- Pe recepție, deschideți meniul **Acțiuni** (⋮) și selectați **Tipăriți → Recepție (NIR)**.

Butonul **Tipărește** din antet tipărește lista de ridicare, nu NIR-ul.

## 7. Creați și confirmați factura

Nota contabilă se generează la factură, nu la recepție. Dacă factura nu sosește până la sfârșitul lunii, anunțați contabilul (408).

- Pe comandă, apăsați **Încarcă factură** și selectați fișierul furnizorului. Alternativ, folosiți **Creați facturi** din lista comenzilor.
- Verificați liniile și completați **Data facturii**.
- Apăsați **Confirmă**.

![Factura furnizorului în ciornă, cu butonul Confirmă](images/ac008_08_confirmare_factura.png)

Nota facturii din exemplu: **371** debit 116 lei, **4426** debit 24,36 lei și **401** credit 140,36 lei.

## Scanare pe formularul recepției

Această variantă apare numai dacă funcția este instalată la dumneavoastră. Folosiți-o cu un scaner conectat la calculator, pentru o recepție fără comandă.

- Deschideți **Inventar → Operații → Transferuri → Recepții** și apăsați **Nou(ă)**.
- Completați **Primit de la** și salvați, fără linii.
- Fără a fi într-un câmp de text, scanați produsele. Fiecare scanare adaugă o bucată în **Necesar**.
- Apăsați **Marchează ca de făcut**, verificați cantitățile și apăsați **Validează**.

Pe o recepție venită din comandă, cantitatea este deja completată, deci scanarea adaugă peste ea. În exemplu, 3 bucăți au devenit 4. Puneți întâi cantitatea pe 0.

![Recepție nouă completată prin scanare, cu cantitățile și butonul Marchează ca de făcut](images/ac008_09_scanare_pe_formular.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare **Acest produs nu există.** | Verificați **Cod de bare** pe produs sau pe variantă. |
| Ați primit mai puțin decât ați comandat. | La **Validează** apare **Transfer incomplet**. Alegeți **Creați restanță** sau **Fără restanță**. |
| Butonul **Cod de bare** nu apare. | Verificați dacă aplicația **Cod de bare** este instalată și dacă aveți acces. |
| La scanarea pe formular apare mesajul „Lotul este deja prezent în listă” pentru un produs nou. | Verificați linia adăugată; la produsele fără lot, linia este adăugată. |
| Produsele au loturi sau numere de serie. | Cereți consultantului configurarea tipului de operație înainte de prima recepție. |
| Scanarea pe formular nu funcționează. | Verificați bifa **Permite adăugarea de produse prin scanare** pe tipul de operație. |

**Proces:** AC008
