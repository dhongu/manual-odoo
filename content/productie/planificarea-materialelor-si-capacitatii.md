# Planificarea materialelor și a capacității

Planificatorul avansat calculează ce trebuie cumpărat și produs pentru fiecare comandă de vânzare și la ce dată. El verifică și dacă centrele de lucru au destule ore, astfel încât să promiteți clienților termene realizabile.

Exemplul folosește un dulap metalic făcut din tablă, vopsea și un cadru debitat.

## Înainte de a începe

- Planificatorul avansat este instalat, iar meniul lui se află în **Producție → Planificare avansată**.
- Produsele finite au liste de materiale, cu operații și durate corecte.
- Centrele de lucru au programul de lucru și eficiența completate.
- Componentele au furnizor, preț și termen de livrare, pentru ca datele calculate să fie corecte.
- Pentru planificarea globală și pentru nivelare, aveți drept de manager în planificator.

## 1. Verificați parametrii

- Deschideți **Setări → Inventar → Planificator avansat**.
- Păstrați bifa **Planificare avansată automată**, ca planificarea să pornească la confirmarea comenzii de vânzare.
- Stabiliți **Tampon de siguranță (zile)**, care se adaugă la termenele de livrare.
- Verificați **Fereastră de lansare (zile)**, adică intervalul în care cererile de ofertă și comenzile de producție se pot genera în lot.

![Setările planificatorului, cu termenele implicite, orizontul și fereastra de lansare](images/pla_01_setari.png)

## 2. Stabiliți termenul de livrare pe ofertă

- Deschideți oferta și apăsați **Cea mai devreme dată**, înainte de a răspunde clientului.
- Verificați pentru fiecare produs data, sursa din coloana **Din** și explicația din coloana **Motiv**.
- Dacă data pentru toată comanda este bună, apăsați **Setează ca dată promisă**.

![Fereastra Cea mai devreme dată de livrare, cu data pentru toată comanda](images/pla_02_data.png)

Calculul nu rezervă nimic, astfel că două oferte pot primi aceeași dată. Refaceți calculul înainte de confirmare.

## 3. Confirmați comanda și citiți rezultatul

- Apăsați **Confirmă** pe ofertă, apoi deschideți fila **Planificare avansată**.

**Status planificare** arată dacă data promisă este realizabilă:

- **OK**: materialele și capacitatea permit livrarea la timp.
- **Avertisment**: livrarea este posibilă, dar marja este mică.
- **Blocat**: data nu se poate respecta, iar mesajul arată componenta critică și prima dată realizabilă.

![Comanda blocată, cu data dorită, data efectivă și componenta critică](images/pla_03_blocat.png)

La o comandă blocată, grăbiți componenta critică sau stabiliți cu clientul altă dată, apoi apăsați **Recalculează planificarea**.

## 4. Lansați achizițiile și producția

- Deschideți **Planificare avansată → Planificare → Comenzi planificate**.

Lista este grupată pe produse, iar fiecare rând este o propunere de achiziție sau de producție, cu datele și starea ei.

![Comenzile planificate, grupate pe materii prime, produse finite și semifabricate](images/pla_04_comenzi.png)

- Folosiți filtrul **De lansat**, ca să vedeți numai comenzile din fereastra de lansare.
- Selectați rândurile de achiziție și alegeți **Acțiuni → Generează cereri de ofertă**.
- Selectați rândurile de producție și alegeți **Acțiuni → Generează OF-uri**.
- Citiți notificarea, care arată documentele create și comenzile sărite.

![Notificarea cu trei comenzi de producție generate și cu o comandă aflată în afara ferestrei de lansare](images/pla_05_lansare.png)

Cererile pentru același furnizor, cu date apropiate, se adună într-un singur document. Verificați cantitățile și prețurile înainte de a trimite cererea furnizorului.

:::{important}
Planificatorul propune, dar nu cumpără și nu produce singur. O comandă planificată pe care nu o lansați la timp întârzie livrarea.
:::

## 5. Planificați toate comenzile

Când se schimbă mai multe termene sau stocuri, refaceți planificarea pentru toate comenzile confirmate.

- Deschideți **Planificare avansată → Planificare → Planificare globală**.
- Lăsați **Toate comenzile confirmate** sau alegeți un interval de date.
- Păstrați bifa **Analizare mișcări independente (reaprovizionare)** dacă vreți și propuneri pentru completarea stocului.
- Apăsați **Rulează planificarea globală** și așteptați rezultatul, fără să porniți o a doua rulare.
- Apăsați **Vizualizare comenzi blocate**, ca să tratați întâi comenzile care nu pot fi livrate la timp.

![Fereastra Planificare globală, cu filtrele și cu opțiunile de rulare](images/pla_09_globala.png)

Odoo procesează comenzile după data promisă, astfel încât cele mai urgente primesc primele stocul disponibil.

:::{important}
Nu bifați **Regenerează comenzile planificate nefixate** dacă ați lansat deja documente. Opțiunea șterge și comenzile planificate fixate sau transformate deja în documente, deci se pierde legătura cu ele.
:::

## 6. Verificați materialele

- Deschideți **Planificare avansată → Materiale → Situația materialelor (MD04)** și alegeți produsul.
- Apăsați **Reîmprospătează**, ca lista să includă ultimele mișcări.
- Urmăriți coloana stocului proiectat, în care o valoare negativă arată data la care materialul se termină.

![Situația materialelor pentru un produs, cu intrările, ieșirile și stocul proiectat](images/pla_06_materiale.png)

Coloana **Origine** arată comanda care cere sau acoperă materialul. Pentru a compara situația mai târziu, apăsați **Salvează snapshot**.

În **Materiale → Stoc Proiectat** vedeți și cantitatea pe care o mai puteți promite altor clienți. Un mesaj roșu apare când o cerere nu este acoperită.

## 7. Verificați capacitatea centrelor de lucru

- Deschideți **Planificare avansată → Capacitate → Încărcare centru de lucru**.

Procentul compară orele planificate ale fiecărei comenzi cu orele disponibile în perioada ei de producție. Rândurile galbene sunt între 80% și 100%, iar cele roșii depășesc 100%.

![Încărcarea centrelor de lucru pe săptămâni și pe comenzi](images/pla_07_incarcare.png)

- Pentru totalul pe săptămână, deschideți **Capacitate → Nivelare CRP** și apăsați **Actualizează CRP**.
- Deschideți apoi **Capacitate → CRP — Capacitate**, unde vedeți orele cerute și orele disponibile.

Ecranul adună toate comenzile unei săptămâni, deci aici se vede supraîncărcarea reală. În exemplu, într-o săptămână din februarie, asamblarea are 41,25 ore cerute și numai 34 de ore disponibile.

![Capacitatea săptămânală, cu săptămânile supraîncărcate marcate cu roșu](images/pla_08_crp.png)

Pentru o săptămână supraîncărcată, adăugați ore de lucru, mutați o comandă sau folosiți nivelarea:

- Deschideți **Capacitate → Nivelare CRP** și alegeți perioada.
- Bifați **Doar vizualizare (fără modificări)**, apăsați **Actualizează + Nivelează** și verificați propunerea.
- Dacă propunerea este bună, debifați opțiunea și apăsați din nou **Actualizează + Nivelează**.

Nivelarea mută cu câte o săptămână comenzile cu cea mai mare marjă, deci verificați apoi termenele promise clienților.

## 8. Urmăriți riscul de livrare

- Deschideți **Planificare avansată → Risc de livrare**, unde apar comenzile care pot întârzia.
- Apăsați **Comenzi cu risc** pentru a vedea ce întârzie comanda.
- Apăsați **Escaladează** pentru a crea o activitate responsabilului.

![Lista Risc de livrare, cu o comandă critică](images/pla_10_risc.png)

Faceți această verificare zilnic, ca să anunțați clientul înainte de termen, nu după.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| „Comanda … nu poate fi confirmată: data de livrare solicitată nu este realizabilă.” | Mutați data promisă la data propusă sau, dacă vreți numai un avertisment, schimbați **La dată imposibilă** din setări. |
| Coloana **Motiv** din **Cea mai devreme dată** înșiră multe săptămâni pline. | Calculul caută cel mult 26 de săptămâni, iar data afișată după ele nu este verificată. Nu o promiteți până nu măriți capacitatea sau nu mutați alte comenzi. |
| Comanda nu are status de planificare. | Produsul nu are listă de materiale, deci creați lista sau urmăriți comanda fără planificator. |
| O comandă de achiziție nu s-a generat. | Citiți motivul din notificare, deoarece de obicei lipsește furnizorul produsului. |
| Cantitatea din cererea de ofertă este de 1.000 de ori mai mare. | Furnizorul are unitatea „ml”, care înseamnă mililitru, deci folosiți „m” pentru metru liniar. |
| Clientul anulează comanda. | Anulați comanda de vânzare. Comenzile planificate se anulează singure, dar documentele deja generate se anulează separat. |
| Planificarea globală nu pornește. | O altă rulare este în curs, deci așteptați să se termine și apoi reluați. |

## Articole conexe

- [Comenzi de producție](comenzi-de-productie.md)
- [Gestionare liste de materiale](gestionare-liste-de-materiale.md)
- [Definire centre de lucru](definire-centre-de-lucru.md)
- [Instrumente de reaprovizionare](../inventar/instrumente-de-reaprovizionare.md)

**Procese:** PD006, PD007
