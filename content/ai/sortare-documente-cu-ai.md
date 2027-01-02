# Sortarea documentelor cu AI

Asistentul AI poate citi documentele dintr-un dosar, le poate redenumi și le poate muta în dosarul potrivit, după regulile pe care le scrieți. Sortarea este utilă pentru un dosar în care ajung documente de mai multe feluri, de exemplu facturi și contracte scanate.

## Înainte de a începe

- Verificați că aveți drepturi de administrator, deoarece numai administratorii pot configura sortarea.
- Alimentați soldul serviciului, așa cum este descris în [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md).
- Creați din timp dosarele de destinație în aplicația **Documente**, deoarece trebuie să le indicați în reguli.

## 1. Deschideți setările de sortare

- În aplicația **Documente**, deschideți dosarul în care ajung documentele nesortate.
- Apăsați cele trei puncte de lângă numele dosarului și selectați **Sortare automată**.

![Meniul dosarului, cu ① opțiunea Sortare automată](images/srt_01_meniu.png)

Odoo deschide fereastra cu regulile, în care găsiți un text de pornire pe care îl puteți modifica sau înlocui.

## 2. Scrieți regulile

- Scrieți câte o regulă pentru fiecare fel de document, de exemplu „Dacă documentul este o factură, mută-l în”.
- Pentru a indica dosarul, tastați „/” și selectați **Selector Înregistrări**.
- Căutați dosarul, selectați-l, apoi apăsați **Inserează**.

![Alegerea dosarului de destinație, cu ① butonul Inserează](images/srt_03_dosar.png)

- La **Ce acțiuni poate efectua AI-ul?**, păstrați numai acțiunile de care aveți nevoie.

| Acțiunea | Ce face |
|---|---|
| **Instrument AI: mută în dosar** | mută documentul într-unul dintre dosarele din reguli |
| **Instrument AI: redenumește fișierul** | schimbă numele documentului, după formatul scris în reguli |
| **Factură client** | creează o factură de client pornind de la document |
| **Factură furnizor** | creează o factură de furnizor pornind de la document |

- Apăsați **Salvează**, pentru a activa regulile pe dosar.

![Regulile completate, cu ① textul și dosarele, ② acțiunile permise și ③ butonul Salvează](images/srt_02_reguli.png)

Asistentul mută documente numai în dosarele inserate cu selectorul. Dacă scrieți numai numele dosarului, Odoo afișează un avertisment în fereastră.

:::{important}
Păstrați la început numai acțiunea **Instrument AI: mută în dosar**. Adăugați crearea facturilor după ce ați verificat că documentele sunt recunoscute corect.
:::

## 3. Sortați documentele existente

Regulile se aplică documentelor adăugate de acum înainte. Pentru cele care se află deja în dosar, porniți sortarea manual:

- Selectați documentele cu **Ctrl** (**Cmd** pe Mac) și clic pe numele lor, apoi apăsați **Sortează cu AI** în bara de sus.

![Documentele selectate, cu ① butonul Sortează cu AI](images/srt_04_sorteaza.png)

Odoo aplică regulile pe fiecare document selectat. Dacă selectați peste 50 de documente, sortarea este programată și rulează în fundal.

![Factura scanată, mutată în dosarul Facturi furnizori](images/srt_05_rezultat.png)

## 4. Verificați rezultatul

- Deschideți dosarele de destinație și verificați primele documente sortate, în special pe cele scanate.
- Dacă un document a ajuns în alt dosar, mutați-l manual și completați regula cu un criteriu mai clar.

Documentele primite prin e-mail sunt sortate cu o mică întârziere, deoarece Odoo le prelucrează în fundal.

:::{warning}
Conținutul documentelor este trimis serviciului Odoo AI. Nu activați sortarea pe dosare cu acte de identitate, salarii sau alte date sensibile fără acordul companiei.
:::

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Documentul rămâne în dosarul inițial | Verificați că regulile acoperă acel fel de document și porniți sortarea manual. |
| Nu mai vreți sortare pe dosar | Deschideți **Sortare automată** și apăsați **Șterge**. |
| Dosarul conține filme | Mutați-le manual, deoarece asistentul nu prelucrează fișierele video. |
| Butonul **Sortează cu AI** nu apare | Verificați că ați salvat regulile pe dosarul în care se află documentele. |

## Articole conexe

- [Soldul și consumul Odoo AI](configurarea-cheilor-ai.md)
- [Gestionarea documentelor](../documente/gestionare-documente.md)

**Proces:** AI007
