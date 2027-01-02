# Inventariere pe document

Acest articol se aplică numai dacă firma folosește documentele de inventariere. Un document grupează numărarea, o poate tipări pentru comisie și păstrează rezultatul. Fluxul de bază este în articolul [Inventariere fizică](inventariere-fizica.md).

## Înainte de a începe

- Utilizatorul care numără are rolul **Utilizator** în aplicația **Inventar**.
- Validarea cere rolul **Administrator** în aplicația **Inventar**.
- Stabiliți locațiile și produsele de inventariat.

## 1. Creați documentul

- Deschideți **Inventar → Operații → Ajustări → Documente inventariere**.
- Apăsați **Nou(ă)** și completați **Nume**.
- În **locații**, selectați locațiile. Dacă lăsați câmpul gol, Odoo ia toate locațiile interne.
- În **Produse**, selectați produse numai pentru un inventar parțial.
- Verificați **Data inventar**.

Opțiunile documentului:

- **Include produsele epuizate** adaugă și produsele fără stoc.
- **Cantitate Fizică** pornește de la stocul disponibil sau de la zero.
- **Blochează locațiile** oprește intrările și ieșirile din locații cât timp numărați. Blocarea cuprinde toate produsele și sublocațiile, chiar dacă ați completat **Produse**.
- **Numărare oarbă** ascunde stocul din Odoo persoanelor care numără și care nu sunt administratori. Cantitățile pornesc de la zero.

Alegeți **Blochează locațiile** și **Numărare oarbă** înainte de pornire. După aceea nu le mai puteți schimba.

![Document de inventariere în starea Ciornă, pentru Raft C, cu locațiile blocate](images/inv_09_document_nou.png)

## 2. Porniți inventarul

:::{important}
Cu **Blochează locațiile**, nimeni nu poate valida livrări, recepții sau transferuri din aceste locații. Anunțați colegii înainte.
:::

Blocarea nu oprește vânzarea în magazin. Casierul încasează bonul și nu primește niciun mesaj, dar transferul de stoc al bonului rămâne nevalidat. Până îl validați, stocul din Odoo este mai mare decât cel de pe raft. De aceea, numărați după închiderea magazinului.

- Apăsați **Pornire inventar**.

Odoo trece documentul în starea **În desfășurare** și creează o linie pentru fiecare produs cu stoc.

## 3. Tipăriți lista de numărare

- Înainte de numărare, apăsați **Tipărește lista de numărare**.

Lista arată cantitatea teoretică, o coloană liberă pentru **Cantitate faptică** și valorile.

![Lista de numărare, cu cantitățile teoretice și coloana faptică liberă](images/inv_11_lista_de_numarare.png)

:::{important}
Coloanele de valoare și de diferență folosesc cantitățile deja introduse în sistem. Tipăriți lista înainte de numărare.
:::

Cu **Numărare oarbă**, lista se tipărește fără stoc și fără valori.

## 4. Completați cantitățile

- Apăsați **Continuare**, ca să deschideți liniile.
- În coloana **Cantitate Fizică**, completați cantitatea numărată.
- Dacă găsiți un produs care lipsește, adăugați o linie nouă.
- Pentru un raft găsit gol, completați 0 și selectați **E Ok**.

Liniile cu diferență apar cu roșu. Odoo selectează **E Ok** când modificați cantitatea.

![Liniile inventarului, cu două minusuri și coloana E Ok selectată](images/inv_10_linii_document.png)

## 5. Tratați liniile nenumărate

Faceți acest pas înainte de **Terminare numărare**. După aceea, butoanele nu mai apar.

- Apăsați **Inventar nou pentru Not ok**, ca să mutați liniile fără **E Ok** într-un document nou. Dacă primul document blochează locațiile, le blochează și cel nou. Blocarea se ridică după ce le validați pe amândouă.
- Apăsați **Elimină liniile Not ok**, dacă produsele nu se mai inventariază acum.

## 6. Terminați numărarea

- La numărarea oarbă, apăsați **Terminare numărare**. Toate liniile au **E Ok**.

Documentul trece în starea **Numărat** și liniile nu se mai pot modifica. Locațiile rămân blocate până la validare.

Fără numărare oarbă, pasul este opțional. Un administrator de stoc poate redeschide numărarea cu **Reia numărarea**.

## 7. Verificați și validați

- Verificați pe document **Valoare teoretică**, **Valoare numărată** și **Valoare diferență**.
- Apăsați **Validare inventar**.

**Valoare diferență** este o estimare, calculată înainte de validare. Valoarea înregistrată poate fi diferită, de exemplu la metoda FIFO. **Prețul** de pe linie poate stabili valoarea plusurilor. Nu îl modificați fără acordul contabilului.

Odoo corectează stocul și trece documentul în starea **Validat**. Blocarea locațiilor se ridică.

![Documentul validat, cu valorile și butonul Mișcări produs](images/inv_12_document_validat.png)

## 8. Tipăriți documentele

- În meniul **Tipăriți**, alegeți **Diferențe inventar** pentru lista plusurilor și minusurilor.
- Alegeți **Poziții inventar** pentru lista completă, cu cantitățile finale.

Dacă firma folosește închiderea de inventar pentru România, documentul are și:

- datele comisiei de inventariere;
- butoanele **Proces-Verbal Inventariere**, **Decizie Imputare** și **Decizie Casare**;
- tipul diferenței pe linie;
- butonul **Generare note contabile**, după validare.

Comisia stabilește tipul fiecărui minus: **Minus neimputabil**, **Minus justificat (fără ajustarea TVA)**, **Minus imputabil** sau **Casare**. Odoo propune **Minus neimputabil**. Tipul ales influențează TVA. Alegeți **Minus justificat** numai cu documente doveditoare.

După validare, contabilul verifică tipurile și conturile, apoi apasă **Generare note contabile**. Odoo creează notele care lipsesc: diferențele de stoc, ajustarea TVA și imputarea. Folosiți butonul numai pe documentele pornite cu **Pornire inventar**.

**Proces-Verbal Inventariere** tipărește comisia, gestionarul și diferențele. Verificați conținutul cu contabilul înainte de semnare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ce înseamnă **Valoare** în lista de numărare? | Cantitatea faptică înmulțită cu **Preț** de pe linie. |
| Apare mesajul **Locația … este blocată de inventarul …, care este în desfășurare.** | Așteptați validarea inventarului sau anulați-l. Apoi validați transferul din nou. |
| Apare mesajul **Locația … este deja blocată de inventarul …** la pornire. | Validați sau anulați primul inventar. Altfel, porniți-l pe al doilea fără **Blochează locațiile**. |
| Ați vândut în magazin cât timp locația era blocată. | Dacă ați vândut după numărare, validați transferurile bonurilor după inventar, din **Operații → Transferuri → Livrări**. Dacă ați vândut înainte de numărare, nu le validați și anunțați contabilul: marfa s-ar descărca de două ori. |
| Vreți să renunțați la inventar. | Apăsați **Anulează inventar**. Documentul revine în ciornă și liniile se pierd. |
| Ați validat inventarul cu o cantitate greșită. | Un document validat nu se anulează. Faceți un inventar nou. |
| Butonul **Validare inventar** nu apare. | La numărarea oarbă, apăsați întâi **Terminare numărare**. Verificați și rolul de administrator. |

**Proces:** ST006
