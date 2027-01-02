# Controlul accesului pentru asistentul AI

Pe lângă drepturile din Odoo, puteți stabili printr-o politică ce are voie un asistent AI extern: ce date citește, ce câmpuri nu vede și ce poate modifica. Fiecare apel rămâne într-un jurnal.

Articolul este pentru administratori și descrie extensia Terrabit **Server MCP**. Conectarea aplicației AI este descrisă în [Lucrul în Odoo dintr-un asistent AI](acces-mcp.md).

## Înainte de a începe

- Verificați că în meniul principal apare aplicația **Server MCP**. Dacă lipsește, cereți instalarea extensiei.
- Creați un utilizator separat pentru asistent, cu drepturi numai în aplicațiile necesare.
- Stabiliți ce date nu trebuie să ajungă la furnizorul aplicației AI, de exemplu costurile și marjele.

Politica nu adaugă drepturi: ea doar restrânge ce poate face utilizatorul în Odoo.

## 1. Creați politica

- Deschideți **Server MCP → Configurare → Politici** și apăsați **Creare din șablon**.
- La **Șabloane** ①, alegeți domeniul de lucru. Puteți alege mai multe șabloane.
- Verificați numele politicii ②, apoi apăsați **Creare politică**.

![Crearea politicii, cu ① șablonul Vânzări și ② numele politicii](images/cam_01_sablon.png)

| Șablonul | La ce folosește |
|---|---|
| **Vânzări**, **Achiziții**, **Suport** | lucrul zilnic al echipei, inclusiv creare și modificare |
| **Catalog produse**, **Prețuri produs** | întreținerea produselor și a prețurilor |
| **Stoc**, **Contabilitate**, **Raportare** | numai citire, pentru întrebări și rapoarte |

## 2. Verificați ce vede asistentul

Fila **Modele** conține câte un rând pentru fiecare tip de document la care asistentul are acces.

- Păstrați bifa **Mascare date personale** ①. Codul fiscal, IBAN-ul, CNP-ul, salariile și data nașterii ajung la asistent ca „\*\*\*”.
- Debifați crearea și modificarea ② acolo unde asistentul trebuie numai să citească.
- În **Câmpuri ascunse** ③, adăugați informațiile pe care asistentul nu trebuie să le vadă deloc.
- În **Filtru pe înregistrări**, puteți limita documentele, de exemplu numai la comenzile utilizatorului conectat: `[('user_id', '=', user.id)]`.
- Ștergeți rândurile de care nu aveți nevoie.

![Politica asistentului, cu ① mascarea datelor personale, ② dreptul de creare și modificare și ③ câmpurile ascunse](images/cam_02_politica.png)

:::{important}
Numele, adresa de e-mail și telefonul nu sunt mascate automat. Adăugați-le la **Câmpuri mascate**, dacă nu trebuie să iasă din companie.
:::

:::{important}
Mascarea nu se aplică în rapoartele PDF. Șablonul **Vânzări** bifează **Atașamente** pe comenzi; debifați coloana, dacă documentele conțin date sensibile.
:::

În partea de sus puteți limita numărul de apeluri pe minut și volumul de date pe zi. Valoarea 0 la plafoanele zilnice înseamnă fără limită.

Filtrul se aplică numai tipului de document de pe rândul lui. Filtrul de pe comenzi nu ascunde, de exemplu, facturile sau clienții.

## 3. Atribuiți politica

- Deschideți **Setări → Utilizatori & Companii → Utilizatori** și selectați utilizatorul asistentului.
- În fila **Drepturi de acces**, la **Server MCP**, alegeți **Utilizator** ①.
- La **Politică MCP** ②, selectați politica, apoi salvați.

![Drepturile utilizatorului, cu ① rolul Server MCP și ② politica atribuită](images/cam_03_utilizator.png)

Fără rol, conectarea este refuzată. Cu rol, dar fără politică, aplicația AI se conectează, însă orice cerere de date este refuzată.

## 4. Hotărâți dacă asistentul poate scrie

După instalare, asistentul poate numai să citească, chiar dacă politica permite modificări.

- Deschideți **Server MCP → Configurare → Setări**.
- Bifați **Permite clienților AI să scrie** ① numai după ce ați verificat politicile, apoi apăsați **Salvează**.

![Setările Server MCP, cu ① scrierea, ② cererile de acces și ③ aprobatorul](images/cam_04_setari.png)

Setarea se aplică tuturor politicilor. Pentru un asistent care trebuie doar să citească, păstrați în politica lui numai dreptul de citire.

:::{important}
Șablonul **Vânzări** permite și confirmarea ofertelor. Dacă nu doriți acest lucru, eliminați acțiunea din fila **Unelte** a politicii.
:::

## 5. Permiteți conectarea aplicațiilor web

Claude și ChatGPT se conectează fără cheie, printr-o pagină de aprobare din Odoo. După instalare, această cale este oprită. Aplicațiile conectate cu cheie API nu au nevoie de ea.

- Verificați că Odoo se deschide din internet, la o adresă care începe cu `https://`.
- În **Server MCP → Configurare → Setări**, la **OAuth**, bifați **Autoînregistrare OAuth MCP** ① și **Documente de metadate client OAuth MCP** ②.
- Păstrați în **Gazde permise OAuth MCP** ③ numai aplicațiile folosite în companie. Lista inițială conține Claude și ChatGPT.
- La **Valabilitate conexiune OAuth MCP (zile)** ④, stabiliți după câte zile de neutilizare trebuie reluată aprobarea, apoi apăsați **Salvează**.

![Setările OAuth, cu ① și ② înregistrarea aplicațiilor, ③ gazdele permise și ④ valabilitatea conexiunii](images/cam_05_oauth.png)

Fiecare utilizator aprobă apoi aplicația, așa cum este descris în [Lucrul în Odoo dintr-un asistent AI](acces-mcp.md). Conexiunile tuturor utilizatorilor apar la **Server MCP → Accesul meu → Conexiuni OAuth**, unde le puteți revoca.

## 6. Aprobați o cerere de acces

Când are nevoie de alte date, asistentul poate trimite o cerere, dar accesul începe numai după aprobarea unui administrator.

- În setări, bifați **Cereri de acces MCP** ② și alegeți aprobatorul ③. Acesta trebuie să fie administrator.
- Deschideți **Server MCP → Accesul meu → Cereri de acces** și selectați cererea.
- Citiți motivul, tipul de document și operația cerută.
- Dacă doriți alt termen decât cel cerut, completați **Valabil până la** ①.
- Apăsați **Aprobare** ② sau **Refuzare**.

![Cererea de acces, cu ① termenul și ② butonul Aprobare](images/cam_06_cerere.png)

Accesul este personal și se oprește la termenul stabilit. Aprobarea nu dă drepturi noi în Odoo: dacă utilizatorul nu are acces la acele documente, asistentul nu le va găsi.

## 7. Urmăriți activitatea

- Deschideți **Server MCP → Raportare → Jurnal apeluri**. Erorile sunt afișate cu roșu.
- Deschideți un rând, pentru a vedea cererea asistentului și mesajul primit.

![Jurnalul apelurilor, cu două cereri refuzate de politică](images/cam_07_jurnal.png)

- Deschideți **Server MCP → Raportare → Utilizare zilnică**, pentru a vedea câte apeluri și câte date a citit fiecare utilizator.

![Utilizarea zilnică pe utilizator: apeluri, rânduri și octeți](images/cam_08_utilizare.png)

Jurnalul se păstrează 90 de zile. Puteți schimba durata în setări, la **Păstrare jurnal MCP (zile)**.

## Cazuri speciale

| Situația | Ce faceți |
|---|---|
| Conectarea este refuzată cu eroarea 403 | Verificați rolul **Server MCP** al utilizatorului. Dacă politica are **IP-uri permise**, verificați și adresa de pe care se conectează aplicația. |
| „Utilizatorul dumneavoastră nu are atribuită o politică MCP.” | Completați **Politică MCP** în fișa utilizatorului. |
| „Serverul este în modul doar citire.” | Scrierea este oprită în setări. Activați-o numai dacă asistentul trebuie să modifice date. |
| „Această conexiune a fost aprobată doar pentru citire.” | Creați o cheie fără **Doar citire** sau conectați din nou aplicația, dacă modificarea este permisă. |
| Un tip de document nu este disponibil | Adăugați un rând în politică sau aprobați o cerere de acces. |
| Aplicația AI nu se poate înregistra | Bifați opțiunile **OAuth** de la pasul 5 și verificați că adresa aplicației este în lista de gazde permise. |
| „Rate limit exceeded” | Așteptați un minut. Dacă situația se repetă, măriți **Apeluri pe minut** în politică. |
| Asistentul primește „\*\*\*” | Câmpul este mascat intenționat. |
| Accesul aprobat trebuie oprit mai devreme | Deschideți cererea aprobată și apăsați **Revocare**. |

Extensia permite și unelte, cereri predefinite și un glosar de termeni ai companiei. Pentru configurarea lor, adresați-vă consultantului Terrabit.

## Articole conexe

- [Lucrul în Odoo dintr-un asistent AI](acces-mcp.md)
- [Utilizatori și drepturi de acces](../administrare/utilizatori.md)
