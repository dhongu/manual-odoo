# Verificarea zilnică a comenzilor și livrărilor

Odoo caută comenzile și livrările cu probleme și le adună într-o singură listă. Articolul este pentru administratorul vânzărilor, agentul de vânzări și responsabilul de depozit.

Lucrează două mecanisme diferite:

| Cine | Ce face |
|---|---|
| Reguli fixe (11 verificări) | Decid ce este anomalie, scriu mesajul și stabilesc severitatea |
| Model AI, opțional | Grupează anomaliile, le dă o prioritate și scrie explicații, acțiuni și un rezumat |

Modelul AI nu găsește anomalii și nu modifică, nu validează și nu anulează documente. Textul lui este o sugestie. Dacă textul AI contrazice documentul, urmați documentul.

## Înainte de a începe

- Pentru setări aveți nevoie de rolul **Administrator** în **Vânzări** și de dreptul de administrare **Setări**.
- Pentru verificarea la cerere și istoric aveți nevoie de rolul **Administrator** în **Vânzări**.
- Pentru analiza AI aveți nevoie de credite pentru serviciul Odoo AI.

### Ce date pleacă la serviciul AI

La fiecare rulare cu analiză AI, Odoo trimite datele la serviciul Odoo AI, împreună cu identificatorul bazei de date și al contului de credite:

- compania, moneda, perioada verificată și data zilei;
- pentru fiecare anomalie: verificarea, severitatea, comanda, transferul, clientul, agentul de vânzări, valoarea, vechimea și mesajul;
- mesajul conține nume de produse, de transportator sau de adresă de livrare;
- nota transferului și ultimele trei mesaje sau note din istoricul comenzii și al transferului, cel mult 300 de caractere fiecare;
- la livrările fără stoc: produsele, cantitățile necesare, stocul și data următoarei recepții.

Bifa **Anonimizează clienții pentru AI** trimite clientul ca „Customer #” urmat de un număr și înlocuiește numele lui în mesaj. Odoo nu mai trimite atunci nota transferului și mesajele din istoric.

:::{important}
Numele agenților de vânzări și numele companiei pleacă și cu anonimizarea bifată. Înainte de activare, decideți dacă firma poate trimite aceste date.
:::

Asigurați-vă, cu responsabilul cu protecția datelor, că există un temei GDPR pentru trimitere. Aflați ce furnizor de model folosește serviciul, unde prelucrează datele și cât le păstrează. Verificați și costul în credite.

## 1. Configurați verificarea

**Cine face pasul:** administratorul.

- Deschideți **Vânzări → Configurare → Setări**, secțiunea **Verificarea zilnică a livrărilor**.
- Bifați **Verificarea zilnică a comenzilor și livrărilor** și completați setările de mai jos.

| Setare | Ce stabilește | Implicit |
|---|---|---|
| **Perioada verificării zilnice** | **Ieri**, **Ultimele N zile** sau **De la ultima rulare** | **Ieri** |
| **Zile de vechime** | Cât de vechi sunt documentele verificate pentru starea curentă | 90 |
| **Destinatari rezumat** | Cine primește e-mailul; gol înseamnă administratorii vânzărilor | gol |
| **Creează activități** și **Severitate minimă pentru activități** | Activitățile agenților de vânzări | bifat, **Ridicată** |
| **Agent verificare livrări** | Agentul AI; dacă este gol, lucrează doar regulile | completat |
| **Număr maxim de anomalii trimise la AI** | Celelalte anomalii rămân fără explicație | 100 |
| **Limită zilnică de apeluri AI** | Numără fiecare apel; 0 înseamnă fără limită | 5 |

Salvați. Setările sunt separate pe fiecare companie.

:::{important}
Un transfer creat de mai mult de **Zile de vechime** nu mai este verificat, chiar dacă marfa nu a plecat. La verificarea următoare, anomalia lui deschisă apare **Rezolvată**.
:::

![Setările vânzărilor, secțiunea Verificarea zilnică a livrărilor, cu perioada, zilele de vechime, destinatarii și opțiunile de analiză AI](images/vzi_01_setari_verificare_zilnica.png)

## 2. Ajustați regulile

**Cine face pasul:** administratorul vânzărilor.

- Deschideți **Vânzări → Configurare → Verificări livrări**.
- Modificați **Severitate** sau **Prag (zile)**. Debifați **Activ** la verificările care nu vi se potrivesc.

| Cod | Anomalie semnalată |
|---|---|
| C01 | Comandă confirmată cu produse și fără livrare activă |
| C02 | Livrare deschisă trecută de data promisă sau planificată |
| C03 | Comandă în așteptare (restanță) deschisă de cel puțin 7 zile |
| C04 | Linie cu cantitatea livrată peste cea comandată |
| C05 | Comandă de facturat, la cel puțin 3 zile după ultima livrare |
| C06 | Produse facturate de cel puțin 2 zile și nelivrate |
| C07 | Toate transferurile închise, dar produse încă nelivrate |
| C08 | Livrare cu marfa rezervată de cel puțin 2 zile |
| C09 | Livrare fără stoc, cu termen în următoarele 2 zile |
| C10 | Livrare efectuată cu transportator și fără referință de urmărire (AWB) |
| C11 | Adresă fără stradă, oraș, țară, telefon sau cod poștal obligatoriu |

La C02, severitatea devine **Ridicată** de la 3 zile de întârziere și **Critică** de la 7 zile. Pragurile sunt operaționale. Legal, factura se emite cel târziu în ziua 15 a lunii următoare livrării sau încasării avansului. Factura emisă înainte de livrare datorează TVA de la data facturii.

![Lista Verificări livrări, cu referința, numele, severitatea, pragul în zile și comutatorul Activ](images/vzi_02_lista_verificari.png)

## 3. Verificați o perioadă la cerere

**Cine face pasul:** administratorul vânzărilor.

- Deschideți **Vânzări → Raportare → Verifică comenzile și livrările**.
- Alegeți **Perioadă** și, opțional, **Depozite** și **Verificări**. Debifați **Analiză AI** dacă vreți doar regulile.
- Apăsați **Verificare**.

Odoo deschide rularea. Perioada contează doar pentru C01, C04 și C10. Celelalte verificări privesc starea de acum.

![Asistentul Verifică comenzile și livrările, cu perioada, bifa Analiză AI și butonul Verificare](images/vzi_04_asistent_verificare.png)

## 4. Citiți rularea

**Cine face pasul:** administratorul vânzărilor.

Pagina **Rezumat AI** arată rezumatul, grupurile de anomalii și **Stare AI**. Pagina **Anomalii** arată fiecare anomalie.

Dacă **Stare AI** este **Eșuat**, citiți **Eroare AI**. Anomaliile regulilor rămân valabile și fără analiza AI.

Deschideți câteva documente citate și verificați că explicația se potrivește cu ele. Textul din captură este un exemplu, nu o garanție despre ce scrie modelul.

![Rulare de verificare cu rezumatul AI, grupurile de anomalii, numărul pe severitate și Stare AI Finalizat](images/vzi_05_rulare_rezumat_ai.png)

## 5. Lucrați anomaliile

**Cine face pasul:** agentul de vânzări sau responsabilul de depozit.

- Deschideți **Vânzări → Comenzi → Anomalii livrări** sau **Inventar → Operații → Transferuri → Anomalii livrări**.
- Deschideți anomalia și citiți mesajul regulii. Apoi apăsați **Deschide documentul**.
- Rezolvați problema în comandă, în livrare sau în factură.

![Lista Anomalii livrări, filtrată pe cele deschise și grupată pe verificare, cu severitatea, documentul și mesajul](images/vzi_07_lista_anomalii.png)

Butoanele anomaliei schimbă doar starea ei:

| Buton | Efect |
|---|---|
| **Văzută** | Cineva a preluat anomalia |
| **Rezolvată** | Închideți anomalia; dacă regula o găsește din nou, se redeschide |
| **Ignoră** | Verificările următoare nu o mai raportează; completați apoi **Motivul ignorării** |
| **Redeschide** | Readuce o anomalie rezolvată sau ignorată |

Cu rolul **Utilizator: Numai documente proprii** vedeți anomaliile dumneavoastră și pe cele fără agent. Utilizatorii din **Inventar** le văd pe toate.

![Formularul unei anomalii critice, cu mesajul regulii, analiza AI și butoanele Văzută, Rezolvată și Ignoră](images/vzi_08_anomalie_detaliu.png)

Comenzile și transferurile cu anomalii deschise au și butonul **Anomalii**.

![Comanda de vânzare cu butonul Anomalii lângă butonul Livrare](images/vzi_09_comanda_buton_anomalii.png)

## 6. Primiți verificarea zilnică

Dacă verificarea zilnică este bifată, Odoo o rulează automat în fiecare zi. Ora implicită este 05:00 UTC.

- Destinatarii primesc pe e-mail numerele pe severitate, rezumatul AI și cel mult 20 de anomalii.
- Agentul de vânzări primește activitatea **Verificare livrări** pentru anomaliile de la pragul ales în sus.

E-mailul nu pleacă dacă rularea nu are anomalii deschise. Verificarea la cerere nu trimite e-mail și nu creează activități.

![Comanda de vânzare cu activitatea Verificare livrări atribuită agentului de vânzări](images/vzi_11_activitate_agent.png)

Istoricul este în **Vânzări → Raportare → Rulări verificare livrări**. În rulare aveți butoanele **Rulează din nou** și **Trimite rezumatul**.

## Ce este automat și ce decideți dumneavoastră

| Automat | Decizia dumneavoastră |
|---|---|
| Căutarea anomaliilor și mesajul lor | Ce verificări și praguri folosiți |
| Gruparea, prioritatea și textele AI | Dacă explicația AI este corectă |
| Închiderea anomaliilor pe care regulile nu le mai găsesc | Livrarea, facturarea, AWB-ul, adresa |
| E-mailul și activitățile zilnice | Ce ignorați și ce date trimiteți la AI |

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| O anomalie veche apare **Rezolvată**, deși documentul nu s-a schimbat | Transferul a fost creat de mai mult de **Zile de vechime** și nu mai este verificat. Căutați separat în **Inventar** livrările vechi nevalidate sau măriți valoarea. |
| Prima rulare găsește prea multe anomalii | Micșorați **Zile de vechime** și ajustați pragurile. |
| Nu sosește e-mailul | Verificați bifa zilnică, destinatarii, existența anomaliilor și serverul de e-mail. |
| Folosiți un asistent AI extern, conectat la Odoo | Este o configurare separată, descrisă în [Lucrul în Odoo dintr-un asistent AI](../ai/acces-mcp.md). Datele ajung la furnizorul acelui asistent. |
