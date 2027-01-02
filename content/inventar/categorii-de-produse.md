# Categorii de produse

Categoria grupează produsele și stabilește cum se calculează costul lor și în ce conturi se înregistrează. De aceea, categoriile se pregătesc împreună cu contabilul, înainte de a crea produsele.

## Înainte de a începe

- Planul de conturi este verificat (vedeți [Administrarea planului de conturi](../contabilitate/plan-de-conturi.md)).
- Aveți dreptul **Administrator** în aplicația **Inventar**.
- Contabilul a stabilit metoda de cost și conturile pentru fiecare fel de stoc: mărfuri, materii prime, materiale, produse finite.

## 1. Deschideți lista categoriilor

- Deschideți **Inventar → Configurare → Produse → Categorii**.
- Verificați ce categorii există, ca să nu creați încă una cu același rol și cu alte conturi.

![Lista categoriilor de produse](images/cat_02_lista.png)

Câteva categorii vin cu Odoo și au denumiri în engleză, dar le puteți redenumi sau înlocui cu ale dumneavoastră.

## 2. Creați categoria

- Apăsați **Nou(ă)** și scrieți denumirea ①, de exemplu **Mărfuri**.
- La **Părinte**, alegeți categoria din care face parte, dacă vreți o structură pe mai multe niveluri.

Împărțiți categoriile după conturi și după modul de lucru cu stocul, iar pentru marcă, culoare sau mărime folosiți atribute.

## 3. Alegeți metoda de cost

Metoda de cost hotărăște la ce valoare iese produsul din stoc.

- La **Metodă de cost** ②, alegeți una dintre opțiuni:
  - **Preț standard**: costul este cel scris pe produs și îl schimbați dumneavoastră;
  - **Primul intrat primul ieșit (FIFO)**: produsele ies la costul celor mai vechi intrări;
  - **Cost mediu ponderat (CMP)**: costul se recalculează la fiecare intrare.

Metoda trebuie să fie cea din politica contabilă a firmei și se păstrează de la un an la altul.

## 4. Alegeți evaluarea stocului

- La **Evaluare stocuri** ③, alegeți când se înregistrează stocul în contabilitate:
  - **Perpetuă (la facturare)**: notele contabile se fac în timpul lunii, la facturare sau la mișcarea stocului, după funcțiile instalate;
  - **Periodic (la închidere)**: valoarea stocului se înregistrează la închiderea perioadei.

:::{important}
Nu schimbați metoda de cost sau evaluarea la o categorie care are deja stoc. Ea înseamnă schimbarea politicii contabile, deci trebuie justificată și aprobată, apoi aplicată împreună cu echipa de implementare.
:::

## 5. Completați conturile

Conturile de pe categorie se folosesc la toate produsele ei care nu au conturi proprii.

- Completați **Cont de venituri** ④, **Cont de cheltuieli** ⑤ și **Cont stoc** ⑥.
- Verificați cu contabilul conturile pentru facturi de primit și de întocmit, mai ales la alte stocuri decât mărfurile.
- Cereți contabilului contul potrivit la **Variație stoc**, de regulă 607 la mărfuri și 601 la materii prime. Câmpul ține de contul de stoc, deci modificarea se aplică tuturor categoriilor cu același cont.
- Salvați categoria, pentru ca produsele noi din ea să preia conturile.

![Categoria Mărfuri cu metoda de cost, evaluarea și conturile](images/cat_01_formular.png)

:::{important}
O categorie nouă pornește cu contul de stoc 301, chiar dacă veniturile și cheltuielile sunt 707 și 607. La mărfuri, înlocuiți 301 cu 371 și verificați din nou **Variație stoc**.
:::

Conturile uzuale pentru câteva feluri de produse sunt cele de mai jos, iar contabilul le confirmă pe cele folosite de firmă.

| Categorie | Cont stoc | Cont de cheltuieli | Cont de venituri |
|---|---|---|---|
| Mărfuri | 371 | 607 | 707 |
| Materii prime | 301 | 601 | – |
| Produse finite | 345 | 711 | 7015 |
| Servicii | – | 628 | 704 |

Materiile prime pe care le revindeți se trec întâi la mărfuri, cu conturile 371, 607 și 707. Contul 628 se folosește la serviciile cumpărate, iar 704 la cele prestate clienților.

## 6. Verificați categoria

- Alegeți categoria pe un produs de probă și faceți cu el o recepție și o livrare, într-o bază de test.
- Verificați notele contabile împreună cu contabilul, înainte ca operatorii să înceapă lucrul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La validarea unei livrări apare mesajul „Lipsește contul de debit la generarea mutării contabile …” | Produsul nu are categorie sau categoria nu are toate conturile. La livrările cu aviz, poate lipsi și contul de facturi de întocmit (418) din setările companiei. |
| Un singur produs are nevoie de alt cont | Completați contul pe pagina **Contabilitate** a produsului. El are prioritate față de categorie. |
| Metoda de cost nu apare pe categorie | Aplicația de evaluare a stocului sau dreptul dumneavoastră lipsește. Întrebați administratorul. |
| Firma are mai multe companii | Metoda de cost și conturile se completează separat, în fiecare companie. |
| Vreți să ștergeți o categorie folosită | Mutați întâi produsele ei în altă categorie. |

## Articole conexe

- [Gestionare produse](gestionare-produse.md)
- [Produse de tip serviciu](produs-serviciu.md)
- [Bon de consum](bon-de-consum.md)

**Proces:** PB005
