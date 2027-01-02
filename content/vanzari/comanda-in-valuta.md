# Comandă de vânzare în valută

Acest articol este pentru firmele care negociază prețurile în valută, de exemplu în euro, dar facturează în lei.

Fără modulul Terrabit, factura preia moneda comenzii. Cu modulul, factura primește moneda jurnalului ales pe comandă. Dacă nu există o astfel de monedă, factura este în lei. Odoo convertește prețurile din comandă în moneda facturii.

:::{warning}
Regula se aplică tuturor facturilor create din comenzile de vânzare.
:::

## Înainte de a începe

- Aveți modulul Terrabit pentru moneda facturii instalat.
- Valuta este activă și are cursuri. Le găsiți în **Contabilitate → Configurare → Valute**, în pagina **Tarife** a valutei.
- Un curs se aplică din ziua următoare datei lui. Cursul publicat de BNR astăzi se introduce cu data de astăzi.
- Există o listă de prețuri în valută. Vedeți articolul [Configurare liste de preț](configurare-liste-de-pret.md).
- Aveți dreptul de a crea facturi.
- Pentru avansuri, câmpul **Cont plată în avans** este completat în **Contabilitate → Configurare → Setări**. Cereți contul de la contabil.

:::{important}
La importul automat de la BNR, Odoo înregistrează cursul cu data zilei următoare publicării. Îl aplică deci cu o zi mai târziu decât la introducerea manuală. Verificați **Curs client** pe fiecare factură. Dacă diferă de cursul cerut, scrieți cursul corect.
:::

## 1. Creați comanda în valută

- Deschideți **Vânzări → Comenzi → Oferte** și apăsați **Nou(ă)**.
- Selectați clientul în câmpul **Client**.
- Selectați lista de prețuri în valută în câmpul **Listă de prețuri**.
- Adăugați produsele și verificați prețurile. Prețurile sunt în valuta listei.
- Apăsați **Confirmă**.

Comanda rămâne în valută.

![Comandă confirmată, cu lista de prețuri în euro](images/cvv_01_comanda_eur.png)

## 2. Creați factura

Dacă produsul se facturează după cantitățile livrate, validați întâi livrarea. Vedeți articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

- Pe comanda confirmată, apăsați **Crează factura**.
- Selectați **Factură normală**, apoi apăsați **Creează ciornă**.

![Fereastra de creare a facturii](images/cvv_02_creare_factura.png)

- Verificați câmpul **Moneda** de pe factură.
- Verificați câmpul **Curs client**. El arată câți lei valorează o unitate de valută.
- Verificați coloana **Preț** de pe fiecare linie.
- Verificați banda **Total în moneda comenzii**, deasupra facturii. Ea arată și **Bază** și **TVA** în valută.

Pentru prețul fiecărei linii în valută, afișați coloana opțională **Preț în moneda comenzii**.

![Factura ciornă în lei, cu Curs client și prețul convertit](images/cvv_03_factura_lei.png)

Odoo folosește cursul valabil la data facturii, adică ultimul curs cu o dată anterioară. Dacă toată marfa a fost livrată într-o singură zi, înainte de factură, folosește cursul valabil în ziua livrării. La livrări în zile diferite, verificați cursul fiecărei livrări.

La o livrare parțială, verificați **Curs client**. Sau facturați separat cantitatea livrată.

:::{important}
Comparați cursul folosit cu ultimul curs comunicat de BNR înainte de ziua livrării. Dacă factura este emisă înainte de livrare, comparați cu ultimul curs dinaintea datei facturii.
:::

## 3. Completați data facturii

- Completați câmpul **Data facturii**.
- Verificați **Curs client** și prețurile.
- Salvați factura. Banda cu totalurile în valută se actualizează după salvare.

Când modificați **Data facturii**, Odoo recalculează cursul și prețurile. Recalcularea pornește din prețul din comandă și ține cont de unitatea de măsură a liniei.

![Factura cu data schimbată și prețul recalculat](images/cvv_04_data_facturii.png)

După salvare poate apărea mesajul **Data la care devine exigibilă taxa s-a schimbat**, deși prețurile sunt deja recalculate. Verificați prețurile. Dacă aveți un curs convenit, nu apăsați **Convertește din nou la cursul curent**.

:::{important}
La schimbarea datei se pierd prețurile modificate manual pe liniile venite din comandă. Completați întâi data, apoi modificați prețurile.
:::

Liniile adăugate manual pe factură nu sunt recalculate de modul.

## 4. Introduceți cursul convenit cu clientul

Faceți acest pas numai dacă prin contract se aplică alt curs. Întrebați contabilul dacă acest curs se poate folosi și pentru TVA.

- Stabiliți întâi **Data facturii**.
- Scrieți cursul în câmpul **Curs client**.
- Verificați prețurile. Odoo le recalculează imediat.

![Factura cu cursul convenit cu clientul](images/cvv_05_curs_convenit.png)

Dacă apoi schimbați data, Odoo înlocuiește cursul scris de dumneavoastră. Apare mesajul **Cursul clientului a fost înlocuit**. Scrieți din nou cursul convenit. Dacă goliți câmpul, revine cursul din Odoo.

Salvați factura, apoi verificați banda cu totalurile în valută.

## 5. Confirmați factura

- Apăsați **Confirmă**.

Dacă data cursului s-a schimbat față de ciornă, Odoo convertește din nou prețurile. Cursul vechi și cel nou apar în istoricul facturii, în dreapta. Cursul scris de dumneavoastră și prețurile modificate manual se păstrează. O factură fără dată primește data de azi.

![Factura confirmată, cu mențiunea reconversiei în istoric](images/cvv_07_validare_reconversie.png)

Pe o ciornă poate apărea mesajul **Data la care devine exigibilă taxa s-a schimbat**, de exemplu după o livrare cu altă dată. Pentru cursul Odoo, apăsați **Convertește din nou la cursul curent**. Butonul înlocuiește și cursul sau prețurile scrise manual.

![Ciornă cu avertismentul și butonul de reconversie](images/cvv_06_avertisment_data.png)

## 6. Tipăriți cursul și totalurile în valută

Acest pas este opțional. Administratorul îl activează o singură dată, pentru fiecare companie.

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Valute**.
- Bifați **Tipărește cursul comenzii** sau **Tipărește totalurile în moneda comenzii**. Salvați.

Factura tipărită arată atunci, sub totaluri:

- **Curs valutar**, de exemplu 1 EUR = 5,0000 RON (28.12.2026);
- **Bază în EUR**, **TVA în EUR** și **Total în EUR**.

Data de lângă curs este ziua în care cursul se aplică, nu ziua publicării. Un curs scris de mână apare fără dată. Totalul în valută poate diferi cu câțiva bani din cauza rotunjirii.

Mențiunea este informativă. Pentru contabilitate și TVA contează sumele în lei.

## Comanda cu avans

Pașii pentru avans sunt în articolul [Comandă de vânzare cu factură de avans](comanda-de-vanzare-cu-factura-de-avans.md). La comanda în valută, factura de avans este și ea în moneda facturii.

- În fereastra de facturare, selectați **Plată în avans (procent)** sau **Plată în avans (valoare fixă)**.
- Introduceți valoarea fixă în moneda comenzii, cu TVA inclus.
- Stabiliți data și cursul pe factura de avans. Dacă ați încasat avansul înainte de factură, scrieți în **Curs client** cursul valabil la data încasării.
- Confirmați factura de avans înainte de a crea factura finală.

![Factura de avans în lei](images/cvv_08_factura_avans.png)

Avansul se scade cu aceeași sumă în lei ca pe factura de avans, chiar dacă s-a schimbat cursul. Odoo adaugă o linie **Ajustare bază** pentru partea acoperită de avans. Dacă suma avansului diferă, nu confirmați factura.

![Factura finală, cu avansul scăzut și linia de ajustare](images/cvv_09_factura_finala.png)

Linia de ajustare nu se recalculează când schimbați data sau cursul în formular. Totalul final îl vedeți după **Confirmă**.

Dacă factura de avans a rămas ciornă, linia de ajustare nu apare. Ștergeți ciorna facturii finale. Confirmați avansul, apoi creați din nou factura finală.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura rămâne în valută. | Verificați jurnalul comenzii: în pagina **Alte informații**, câmpul **Jurnal**, vizibil în modul dezvoltator. Un jurnal în valută dă factura în acea valută. |
| Comanda folosește un șablon de ofertă. | Șablonul poate avea un **Jurnal** propriu. Moneda acelui jurnal devine moneda facturii. |
| Un client cere factură în valută. | Pe factura ciornă, selectați valuta în câmpul **Moneda** și verificați prețurile. Rândul **Curs client** dispare. Pe factura tipărită, verificați tabelul **Taxe RON**, cu TVA în lei. Comparați și cursul folosit pentru TVA cu cel comunicat de BNR. |
| Prețurile nu sunt convertite corect. | Verificați cursurile valutei. Apoi modificați din nou **Data facturii**. |
| Apare mesajul **Nu există curs**. | Cursul lipsește sau este prea vechi. Încărcați cursul și confirmați din nou. |
| Apare mesajul că factura de avans este în altă monedă. | Emiteți avansul și factura finală în aceeași monedă. |
| Faceți o notă de credit. | Nota de credit păstrează prețurile facturii inițiale. |
| Apare mesajul „Nu puteți avea mai multe monede pe aceeași linie de factură.” | Linia provine din comenzi în monede diferite. Facturați comenzile separat. |
