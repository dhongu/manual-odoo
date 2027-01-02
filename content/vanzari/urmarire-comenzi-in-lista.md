# Urmărirea comenzilor și a stadiului lor

Articolul arată unde vedeți dacă o comandă se poate livra, cât s-a livrat și unde a ajuns coletul. Este pentru vânzător, pentru responsabilul magazinului online și pentru cel care dă acces clienților în portal.

Funcțiile de mai jos vin din module separate, deci le vedeți doar pe cele instalate.

## Înainte de a începe

- Aveți nevoie de dreptul de utilizator în **Vânzări**.
- Pentru coloana de stoc de pe linii, aveți nevoie și de drept în **Inventar**.
- Clientul are nevoie de acces la portal: pe contact, **Acțiuni → Permite acces portal**.

## 1. Urmăriți livrarea din listă

- Deschideți **Vânzări → Comenzi → Comenzi** sau **Vânzări → Comenzi → Oferte**.
- Citiți coloana **Stare livrare**.

Albastru înseamnă nelivrat sau început, portocaliu livrat parțial, verde livrat în întregime. Roșu înseamnă că toate livrările sunt anulate. Această stare poate apărea în engleză, **Cancelled**. O ofertă neconfirmată nu are stare de livrare.

![Lista de oferte cu coloana Stare livrare: livrat în întregime, anulat, livrat parțial, nelivrat și o ofertă fără stare](images/urm_01_lista_stare_livrare.png)

- În căutare, apăsați **Livrare în curs**, **Livrat parțial** sau **Livrat în întregime**.
- Pentru totaluri, grupați după **Stare livrare**.

**Livrare în curs** cuprinde și comenzile livrate parțial. Comenzile anulate la livrare nu intră în niciun filtru, dar apar la grupare.

Fiecare schimbare a stării apare în discuția comenzii, cu data și utilizatorul.

![Comandă de vânzare cu istoricul stării livrării în discuție: nelivrat, parțial, apoi livrat în întregime](images/urm_02_istoric_livrare.png)

## 2. Vedeți ce se poate livra

Rândurile verzi sunt ofertele și comenzile pregătite. În căutare, filtrul **Este gata** le arată doar pe acestea.

| Comanda | Când devine verde, după **Politică de livrare** |
|---|---|
| Ofertă, **Cât mai curând posibil, cu restanțe** | Cel puțin o linie are stoc disponibil. |
| Ofertă, **Când toate produsele sunt pregătite** | Toate liniile au stoc disponibil. |
| Comandă confirmată, prima politică | Cel puțin o mișcare are cantitate rezervată. |
| Comandă confirmată, a doua politică | Toate cantitățile de livrat sunt rezervate. |

La oferte, stocul disponibil este cel din gestiune, minus ce aveți deja de livrat. Indicatorul se actualizează și la recepția mărfii, dar nu o rezervă. Comenzile facturate integral și cele anulate nu sunt verzi.

:::{note}
O linie de serviciu nu are stoc. La a doua politică, o ofertă cu transport nu devine verde. La prima politică, o secțiune sau o notă poate face oferta verde fără stoc.
:::

![Lista ofertelor filtrată după Este gata, cu rândurile afișate în verde](images/urm_09_lista_este_gata.png)

### Stocul pe linia comenzii

- În liniile comenzii, deschideți selectorul de coloane și bifați **Disponibil**.

Coloana arată prognoza, apoi stocul, livrările și recepțiile în așteptare. De exemplu, **9.0 = 10.0 -3.0 +2.0**. **N/A** înseamnă că toate valorile sunt zero.

![Linie de comandă cu coloana Disponibil: prognoza 9, din 10 în stoc, minus 3 de livrat, plus 2 de primit](images/urm_10_disponibil_pe_linie.png)

## 3. Găsiți comanda după e-mail sau telefon

- Scrieți în căutare adresa de e-mail sau numărul, chiar parțial.
- Selectați **Caută E-mail pentru** sau **Caută Telefon pentru**.

![Meniul de căutare cu opțiunile Caută E-mail pentru și Caută Telefon pentru](images/urm_11_cautare_email.png)

Odoo caută în datele clientului de pe comandă. Telefonul trebuie scris cu aceleași spații ca pe fișă, deci folosiți un singur grup de cifre.

![Lista comenzilor găsite după telefonul 0264, toate ale aceluiași client](images/urm_12_rezultat_telefon.png)

## 4. Ce vede clientul în portal

Clientul deschide **Contul meu → Comenzi de vânzare** sau **Oferte**.

Coloana **Referință** arată **Referință Client** de pe comandă. O completați pe comandă, în pagina **Alte informații**.

![Lista comenzilor din portal, cu coloana Referință și caseta de căutare](images/urm_03_portal_referinta.png)

Clientul caută după **Caută în referința clientului**, **Caută în Nume** sau **Caută în toate**. Poate sorta după **Nume comandă** sau **Referință client**.

![Portal filtrat după textul PO-2026: trei comenzi care au textul în referință](images/urm_04_portal_cautare.png)

Cu etapa comenzii instalată, portalul are și coloana **Status**. Clientul filtrează după etapă sau după comenzi deschise și închise. Opțiunile **All**, **Open Orders** și **Closed Orders** apar în engleză.

![Lista comenzilor din portal cu coloana Status: așteaptă disponibilitatea, în livrare, livrată și de livrat](images/urm_05_portal_etapa.png)

## 5. Urmăriți etapa comenzilor din magazinul online

Coloana **Etapă** apare în listele **Oferte** și **Comenzi** și pe formularul comenzii. Odoo o calculează singur, deci nu o completați.

| Etapă | Ce înseamnă |
|---|---|
| **Plasată** | Ofertă de pe site trimisă clientului, cu etapa detaliată activă. |
| **În procesare** | Ofertă sau comandă în lucru. |
| **Așteaptă disponibilitate** | Marfa nu este rezervată. |
| **Amânată** | Livrarea este amânată. |
| **De livrat** | Mai aveți produse de livrat. |
| **Pre advice** | Există AWB, dar curierul nu a preluat coletul. Doar cu etapa detaliată. |
| **În livrare** | Coletul este la curier. |
| **Livrată** | Transferurile sunt validate sau curierul a predat coletul. |
| **Anulată** | Comanda este anulată. |

Un coș netrimis nu are etapă.

![Lista comenzilor cu coloana Etapă: de livrat, livrată, în livrare și așteaptă disponibilitatea](images/urm_06_lista_etapa.png)

- În căutare, folosiți filtrele **Plasată**, **În procesare** sau **De livrat**.

![Meniul de filtre cu Plasată, În procesare și De livrat](images/urm_07_filtre_etapa.png)

### Urmărirea coletului

- Deschideți **Vânzări → Configurare → Setări**, secțiunea **Facturare**.
- Bifați **Etapă detaliată a comenzii** și apăsați **Salvează**.

Atunci etapa urmează starea de la curier: AWB generat, apoi **În livrare** și **Livrată**. Aveți nevoie de integrarea cu curierul. Odoo urmărește doar transferurile validate în ultimele 30 de zile.

![Setările Vânzări cu opțiunea Etapă detaliată a comenzii bifată](images/urm_08_setare_etapa.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Coloana **Este gata** este goală | Citiți culoarea rândului sau folosiți filtrul **Este gata**. Coloana nu afișează valori. |
| Coloana **Stare livrare** lipsește | Afișați-o din selectorul de coloane. |
| Stare **Nu a fost livrat**, dar marfa a plecat | Validați livrarea în **Inventar**. |
| Comanda nu se găsește după e-mail | Folosiți criteriul **Client**, care caută și e-mailul contactelor. |
| Căutarea arată de două ori criteriul **Telefon** | Alegeți oricare. Ambele caută în telefonul clientului. |
| Clientul nu vede comanda în portal | Verificați clientul comenzii. Ofertele apar doar după trimitere. |
| Etapa nu s-a schimbat după activarea opțiunii | Se recalculează la următoarea modificare a comenzii. |
| Produsele au fost returnate | Etapa **Returnată** nu se setează automat. |
