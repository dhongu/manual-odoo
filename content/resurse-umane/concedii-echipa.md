# Tabloul de bord al concediilor echipei

Într-un singur ecran vedeți cererile de concediu, soldurile echipei și colegii care lipsesc în aceeași perioadă. Aprobați sau refuzați direct din listă.

## Înainte de a începe

- Aveți nevoie de un utilizator intern cu acces la aplicația **Concediu**.
- Pe fișa fiecărui angajat, completați **Departamentul** și, în pagina **Setări**, aprobatorul de la **Concediu**.
- Pentru solduri, angajații au alocări. Vedeți [Aprobare cerere de concediu](aprobare-cerere-de-concediu.md).

Ce vedeți depinde de rolul dumneavoastră:

| Rol | Angajații din tablou | Butoane de decizie |
|---|---|---|
| **Responsabil: Gestionați toate cererile** sau **Administrator** în **Concediu** | toți, din companiile selectate | da |
| Aprobatorul de concedii al angajatului | angajații pe care îi aprobă și el însuși | da |
| **Manager** de departament | departamentul și subdepartamentele lui | doar dacă este și aprobator |
| Alt angajat | doar el însuși | doar **Anulează**, pe cererile proprii |

## 1. Deschideți tabloul

- Deschideți **Concediu → Concediile echipei**.
- În dreapta sus, selectați anul.

![Pagina Plan pentru anul 2027, cu cele trei carduri și lista de cereri](images/tbc_01_plan.png)

Cardul **De aprobat** numără cererile în așteptare. **Aprobate în** adună zilele aprobate din anul selectat. **Absenți azi** arată câți angajați sunt în concediu astăzi.

## 2. Alegeți cererile de aprobat

- La **Stare**, selectați **De aprobat**.
- La **Departament**, selectați departamentul. Puteți selecta și un **Angajat**.
- Lângă cerere, treceți cu mouse-ul peste pictograma cu persoane, ca să vedeți numele colegilor.
- Verificați suprapunerea, apoi apăsați **Aprobă**.

![Cererile de aprobat din departamentul Vânzări, cu pictograma de suprapunere și butonul Aprobă](images/tbc_02_de_aprobat.png)

Cifra de lângă pictogramă arată câți colegi din același departament lipsesc atunci. Suprapunerea este un semnal, nu blochează aprobarea.

La început, lista arată doar cererile de aprobat și aprobate. Pentru cele respinse sau anulate, selectați **Toate**.

## 3. Aprobați sau refuzați

- Apăsați **Aprobă** pe rândul cererii.
- Pentru o cerere în **A doua aprobare**, apăsați **Validează**.
- Pentru refuz, apăsați **Refuză**.

![Butoanele Aprobă, Validează și Refuză pe rândurile cererilor](images/tbc_03_aprobare.png)

:::{warning}
**Refuză** respinge cererea imediat, fără fereastră de confirmare și fără motiv. Nu refuzați concediile pe care legea vă obligă să le acordați, de exemplu cel de îngrijitor.
:::

Odoo aplică regulile de aprobare ale tipului de concediu. La un tip cu două aprobări, aprobatorul trece cererea în **A doua aprobare**. Un utilizator care poate face și a doua aprobare trece cererea direct în **Aprobat(a)**.

Pentru detalii, apăsați numele angajatului. Cererea se deschide numai dacă aveți acces la ea.

## 4. Urmăriți soldurile echipei

Sub cereri, la **Solduri**, fiecare rând arată zilele pentru un angajat și un tip de concediu cu alocare.

- Verificați **Rămase**, adică **Alocat** minus **Aprobate** și **De aprobat**.
- Verificați textul **expiră pe**, de sub bara **Consum**.
- Pentru o cerere nouă, apăsați **+** pe rândul angajatului.

![Soldurile echipei, cu zilele care expiră și butonul de cerere nouă](images/tbc_04_solduri.png)

**Aprobate** cuprinde și zilele aprobate din viitor. Textul **expiră pe** apare îngroșat când data este aproape. Atunci programați zilele angajatului.

Concediul neefectuat se acordă în 18 luni, începând cu anul următor. Expirarea din Odoo nu stinge singură dreptul.

Soldul este cel din ziua curentă. Pentru un an trecut, este cel de la 31 decembrie, iar pentru un an viitor, cel de la 1 ianuarie.

## 5. Creați o cerere

- După ce apăsați **+**, verificați **Angajat**.
- Selectați **Tip timp** și perioada la **Date**.
- Apăsați **Salvează**.

![Fereastra Concediu, cu angajatul completat din rândul de sold](images/tbc_05_cerere_noua.png)

Pentru o cerere proprie, apăsați **Cerere nouă**, în dreapta sus. Butonul **+** apare doar pentru angajații pentru care puteți crea cereri.

## 6. Analizați concediile

- Deschideți pagina **Analiză**.
- Selectați anul, departamentul sau angajatul.

![Pagina Analiză, cu zilele pe lună, pe tip, pe departament și pe angajat](images/tbc_06_analiza.png)

Analiza numără cererile aprobate și pe cele de aprobat. O cerere care începe într-o lună și se termină în alta intră toată în prima lună. Nu folosiți graficul pentru salarii.

## Ce vede un angajat

Un angajat fără alte roluri vede eticheta **Doar cererile proprii**.

- Pentru a retrage o cerere aprobată, apăsați **Anulează**.
- Completați **Motiv** și apăsați **Anulați timpul liber**.

![Tabloul unui angajat, cu butonul Anulează pe cererile proprii](images/tbc_07_angajat.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Nu apare pictograma de suprapunere | Verificați că angajații au același departament. |
| Lipsește filtrul **Departament** | Vedeți angajați dintr-un singur departament. |
| Un angajat lipsește din **Solduri** | Nu are alocare pe un tip de concediu care o cere. |
| Mesajul **Nu puteți aproba această cerere de concediu.** | Nu aveți dreptul sau cererea are deja o decizie. Reîncărcați pagina. |
| Apare și pagina **Pontaj** | Vedeți articolul [Foaia colectivă de prezență din Pontaj](export-foaie-colectiva-de-prezenta-din-pontaj.md). |

Vedeți și articolele [Cerere de concediu](cerere-de-concediu.md) și [Aprobare cerere de concediu](aprobare-cerere-de-concediu.md).
