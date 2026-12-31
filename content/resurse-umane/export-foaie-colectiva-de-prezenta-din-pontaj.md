# Foaia colectivă de prezență din Pontaj

Odoo propune pontajul lunii din programul de lucru, sărbătorile legale și concediile aprobate. Dumneavoastră corectați doar ce s-a întâmplat altfel, apoi tipăriți sau exportați foaia.

## Înainte de a începe

- Aveți nevoie de dreptul **Responsabil: Gestionați toate cererile** în aplicația **Concediu**.
- Fiecare angajat are contract și program de lucru.

## 1. Generați sărbătorile legale

- Deschideți **Concediu → Management → Generează sărbătorile legale**.
- Completați **An** și verificați lista propusă.
- Apăsați **Generează**.

Odoo nu dublează zilele deja marcate. Generați sărbătorile la începutul anului. Odoo recalculează cererile existente care se suprapun cu ele.

![Fereastra Sărbători legale România, cu anul 2026 și lista zilelor](images/fcp_sarbatori.png)

## 2. Deschideți foaia lunii

- Deschideți **Concediu → Management → Pontaj**.
- Selectați **Luna**, **An** și, dacă doriți, **Departament**.

Cifra din celulă înseamnă orele lucrate. Un cod arată altă situație, de exemplu **SL** sau **CO**, iar legenda de sub foaie explică fiecare cod. La capătul rândului vedeți zilele, orele și numărul de zile pe cod.

![Foaia din decembrie 2026, cu sărbători, un concediu de odihnă, o absență și o delegație](images/fcp_foaie.png)

## 3. Corectați o zi

- Apăsați celula zilei.
- Selectați codul, de exemplu **N** pentru absență nemotivată sau **D** pentru delegație.

Celula primește un colț marcat, iar totalurile se recalculează. Pentru a renunța la corecție, selectați **Înapoi la codul generat**. Zilele din afara contractului nu se pot corecta.

![Meniul de corecție al unei zile, cu lista codurilor și opțiunea Înapoi la codul generat](images/fcp_corectie.png)

Înainte de închidere, corectați orele care diferă de program. Evidența trebuie să arate orele lucrate efectiv.

## 4. Completați motivul corecțiilor

- Deschideți **Concediu → Management → Corecții pontaj** și deschideți grupul lunii.
- Apăsați pe coloana **Motiv**, scrieți motivul și salvați.

Pentru o zi lucrată cu alt orar, afișați și completați coloanele **Ore**, **Început** și **Sfârșit**. Evidența legală cere aceste ore.

![Lista Corecții pontaj, cu motivul fiecărei corecții](images/fcp_corectii.png)

## 5. Verificați luna

- Pe ecranul **Pontaj**, apăsați **Verificări**.
- Citiți lista din fereastra **Verificări pontaj**.
- După corecții, apăsați **Verifică din nou**, apoi **Închide**.

![Ecranul Pontaj, cu butonul Verificări încadrat](images/fcp_butoane_verificari.png)

![Fereastra Verificări pontaj, cu mesajele lunii și butonul Verifică din nou](images/fcp_verificare_fereastra.png)

Verificările caută, de exemplu, concedii neaprobate, sărbători negenerate și corecții fără motiv. Ele nu modifică foaia.

## 6. Tipăriți sau exportați foaia

- Pentru foaia de semnat, apăsați **Tipărește**. Odoo generează un PDF cu legenda și rubricile **Întocmit** și **Aprobat**.
- Pentru Excel, apăsați **Excel**. Fișierul are numele **pontaj_**, urmat de an și lună.

![Ecranul Pontaj, cu butoanele Tipărește și Excel încadrate](images/fcp_butoane_tiparire.png)

![Foaia tipărită în PDF, cu totaluri, legendă și rubrici de semnătură](images/fcp_pdf.png)

## 7. Închideți luna

- Apăsați **Închide luna**.
- Dacă apare o întrebare despre erori sau avertismente, apăsați **Vezi verificările** sau **Închide oricum**.

![Ecranul Pontaj, cu butonul Închide luna încadrat](images/fcp_buton_inchide.png)

Pe foaie apare **Lună închisă**, iar corecțiile nu se mai pot modifica. Un concediu aprobat mai târziu apare totuși pe foaie, deci aprobați toate cererile înainte de închidere.

![Foaia unei luni închise, cu eticheta Lună închisă și butonul Redeschide](images/fcp_luna_inchisa.png)

Doar un utilizator cu dreptul **Administrator** în **Concediu** vede butonul **Redeschide**. Starea fiecărei luni se vede în **Concediu → Management → Luni pontaj**.

## Cazuri speciale

| Situația | Ce se întâmplă |
|---|---|
| Coloana **Program** din Excel este goală | Programul are doar ore pe zi. Completați în program ora de început și de sfârșit: evidența legală le cere. |
| Mai multe situații cad în aceeași zi | Corecția are prioritate. Concediul medical are prioritate față de concediul de odihnă. |
| Angajatul intră în concediu medical în timpul concediului de odihnă | Scurtați întâi concediul de odihnă. Zilele neefectuate se reprogramează. |
| Angajatul este de alt cult | La alt cult creștin diferă Vinerea Mare, Paștele și Rusaliile. Cultele necreștine au zile proprii. Nu le scădeți din concediul de odihnă. |
| Angajatul are bifa **Pe baza prezenței** | Foaia preia orele din aplicația **Prezențe**. |
| Faceți salariile în Odoo | Corectați pontajul înainte de a crea fluturașii lunii. |
| Butonul **Șterge corecțiile** | Apare doar dacă luna are corecții și șterge definitiv toate corecțiile lunii, după confirmare. |

Pentru exportul din lista de angajați, vedeți [Export Foaie Colectivă de prezență](export-foaie-colectiva-de-prezenta.md).
