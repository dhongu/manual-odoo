# Monede și cursuri de schimb

Ca să emiteți sau să primiți documente în valută, activați moneda și păstrați cursurile ei la zi. Odoo transformă fiecare document în lei, la cursul valabil la data lui.

## Înainte de a începe

- Moneda companiei este **RON**.
- Aveți dreptul **Administrator** în aplicația **Contabilitate**.
- Contabilul a stabilit ce curs folosiți, de regulă cel publicat de Banca Națională a României (BNR).

## 1. Activați moneda

- Deschideți **Contabilitate → Configurare → Contabilitate → Valute**.
- Căutați moneda și porniți comutatorul **Activ** ①, pentru ca ea să poată fi aleasă pe oferte, comenzi și facturi.

![Lista valutelor cu monedele active în partea de sus](images/val_01_lista.png)

Activați numai monedele pe care le folosiți, astfel încât operatorii să nu aleagă din greșeală alta.

## 2. Activați actualizarea automată a cursului

Odoo poate prelua singur cursurile de la BNR, deci nu mai trebuie să le introduceți manual.

- Deschideți **Contabilitate → Configurare → Setări** și găsiți secțiunea **Valute**.
- Bifați **Cursuri valutare automate** și alegeți Banca Națională a României la **Service** ①.
- La **Interval** ②, alegeți **Zilnic**. Cu **Manual**, cursurile se aduc doar când apăsați butonul de actualizare.
- Verificați data de la **Următoarea execuție** ③, apoi apăsați **Salvează**.

:::{warning}
Cursul BNR preluat automat primește data din ziua următoare publicării, deci se aplică cu o zi mai târziu. De exemplu, o factură de vineri poate primi cursul publicat miercuri, nu joi. Înainte de a confirma un document în valută, comparați cursul cu cel publicat de BNR în ultima zi bancară dinaintea operațiunii. Dacă diferă, întrebați contabilul.
:::

![Cursurile valutare automate, cu serviciul, intervalul și următoarea execuție](images/val_03_automat.png)

## 3. Verificați sau introduceți cursul manual

- Deschideți moneda din lista de valute și verificați că este activă ①.
- Pe pagina **Tarife**, verificați data și cursul celor mai noi linii, ca să știți dacă actualizarea funcționează.
- Pentru a introduce un curs, apăsați **Adăugă o linie** ② și completați data publicării. Odoo aplică un curs numai documentelor de după data lui. Cursul publicat vineri se scrie cu data de vineri și se aplică de sâmbătă până luni inclusiv.
- Scrieți cursul în coloana **Bază/Unitate** ③, de exemplu **5,12** lei pentru un euro. Cealaltă coloană se calculează singură.

![Cursurile monedei EUR, cu data și valoarea în lei](images/val_02_curs.png)

:::{warning}
Nu scrieți cursul în coloana **Unitate/Bază**. Ea arată câți euro valorează un leu, deci o valoare ca 5,12 ar strica toate conversiile.
:::

## 4. Folosiți moneda pe documente

- Alegeți moneda pe factură înainte de a adăuga liniile, ca prețurile să fie introduse direct în valută.
- Verificați cursul folosit, mai ales la facturile primite cu dată mai veche.

Odoo folosește ultimul curs cu dată anterioară documentului. După un weekend sau o sărbătoare, acesta este cursul din ultima zi bancară dinainte.

La plata facturii, cursul este de obicei altul, iar Odoo înregistrează singur diferența în jurnalul **Diferență curs**.

## 5. Urmăriți soldurile în valută

La sfârșitul lunii, creanțele, datoriile, banca și casa în valută se reevaluează la cursul BNR din ultima zi bancară. Avansurile nu se reevaluează. Pașii sunt în [Reevaluare valutară lunară](reevaluare-valutara-lunara-omfp-1802-fara-stornare.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Această monedă este setată pentru o companie și, prin urmare, nu poate fi dezactivată.” | Este moneda firmei. Păstrați-o activă. |
| Cursul nu s-a actualizat | Apăsați butonul de actualizare din setări. Dacă nu merge, introduceți cursul manual și anunțați echipa de implementare. |
| Cursul de pe factura furnizorului diferă de cel din Odoo | Contabilul stabilește cursul corect, mai ales pentru TVA. |
| Ați corectat un curs introdus greșit | Documentele confirmate își păstrează sumele. Întrebați contabilul dacă trebuie refăcute. |

## Articole conexe

- [Achiziție produse în altă monedă](../achizitii/achizitie-produse-in-alta-moneda.md)
- [Fișa partenerului în valută](fisa-partenerului-in-valuta.md)

**Proces:** PB003
