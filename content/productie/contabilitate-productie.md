# Contabilitatea producției: manopera și producția în curs

Când fabricați un produs, materialele ies din stoc și devin cheltuială, iar produsul finit intră în stoc la costul lui de producție. Odoo face singur aceste note la finalizarea comenzii de producție, dacă produsele sunt în categorii cu evaluare automată și cu conturile potrivite.

Manopera nu are notă proprie pe comandă. Ea intră în costul produsului finit, prin orele lucrate și tariful centrului de lucru, iar cheltuiala cu salariile vine din statul de plată. În acest fel, contul 711 compensează cheltuielile lunii cu valoarea a ceea ce s-a produs și a rămas în stoc.

Articolul arată configurarea, notele unei comenzi terminate și legătura cu vânzarea. Comenzile neterminate la sfârșitul lunii sunt descrise în [Producția în curs la închiderea lunii](productia-in-curs.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Produsul finit are o listă de materiale cu operații (vedeți [Gestionare liste de materiale](gestionare-liste-de-materiale.md) și [Gestionare operații producție](gestionare-operatii-productie.md)).
- Centrul de lucru are completat **Cost pe ora** (vedeți [Definire centre de lucru](definire-centre-de-lucru.md)). Tariful trebuie să cuprindă numai costuri de producție: manopera directă, cu contribuțiile angajatorului, și cota de regie de producție, alocată la capacitatea normală. Cheltuielile generale de administrație nu intră în costul produsului.
- Aveți drept de contabil.

În exemplu, o „Etajeră Demo” se face din 2 plăci PAL a 50,00 lei și un set de feronerie de 20,00 lei, plus 30 de minute de asamblare la 60,00 lei pe oră. Costul unei bucăți este 100,00 + 20,00 + 30,00 = **150,00 lei**.

## 1. Configurați categoriile de produse

Conturile din note se iau de pe categoria produsului, deci aveți nevoie de o categorie pentru materii prime și de una pentru produse finite.

- Deschideți **Inventar → Configurare → Produse → Categorii** și alegeți categoria.
- La **Evaluare stocuri** ①, alegeți **Perpetuă (la facturare)**. Cu evaluarea periodică, comenzile de producție nu fac note contabile.
- La **Metodă de cost** ②, alegeți metoda din politica contabilă. În exemplu este **Cost mediu ponderat (CMP)**.
- Completați **Cont stoc** ③, **Cont de cheltuieli** ④ și **Cont de venituri** ⑤.

| Categorie | Cont stoc | Cont de cheltuieli | Cont de venituri |
|---|---|---|---|
| Materii prime | 301 | 601 | – |
| Produse finite | 345 | 711 | 7015 |

![Categoria Produse finite, cu evaluarea, metoda de cost și conturile 345, 711 și 7015](images/cpr_11_categorie.png)

:::{important}
O categorie nouă pornește cu 301 la stoc și 607 la cheltuieli. Dacă le lăsați așa, consumul ajunge pe 607, iar produsul finit ajunge pe 301. Detalii găsiți în [Categorii de produse](../inventar/categorii-de-produse.md).
:::

## 2. Verificați contul 711 și locația de producție

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Conturi Producție (OMFP 1802)**.
- Verificați **Cont variație stocuri din producție** ①. Acesta este contul cu care se înregistrează intrarea produsului finit în stoc.

![Setarea Cont variație stocuri din producție, cu valoarea 711000](images/cpr_12_cont_711.png)

Contul de manoperă din aceeași secțiune este doar o referință și nu intră în nicio notă.

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Locații** și alegeți locația de tip **Producție**.
- Verificați că **Costul producției** ① este gol.

![Locația de producție, cu câmpul Costul producției gol](images/cpr_13_locatie.png)

:::{important}
Un cont completat aici înlocuiește atât 601 la consum, cât și 711 la obținere. Nu puneți 331: contul 331 se mișcă numai la sfârșitul perioadei, prin 711.
:::

## 3. Finalizați comanda de producție

- Lucrați comanda ca în [Comenzi de producție](comenzi-de-productie.md).
- În pagina **Comenzi de lucru**, verificați **Durata reală** ①, pentru că din ea se calculează manopera. Dacă nu s-a înregistrat niciun timp, Odoo folosește durata estimată.
- Apăsați **Produce**.

![Comanda de 10 bucăți terminată, cu durata reală de 5 ore](images/cpr_14_manopera.png)

:::{important}
Notele poartă data la care apăsați **Produce**, nu data la care s-a lucrat. Terminați în Odoo comenzile lunii înainte de sfârșitul ei. O comandă închisă pe 2 ianuarie are notele în ianuarie.
:::

## 4. Verificați notele comenzii

- Deschideți **Contabilitate → Contabilitate → Tranzacții → Note contabile** și căutați numărul comenzii. Îl găsiți la **Referință**.

Comanda din exemplu are 10 bucăți: 20 de plăci, 10 seturi de feronerie și 5 ore de lucru. Odoo face două note.

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Consum plăci PAL | 601 | 301 | 1.000,00 lei |
| Consum feronerie | 601 | 301 | 200,00 lei |
| Obținerea produselor finite | 345 | 711 | 1.500,00 lei |

![Nota de consum ①, cu 601 în debit și 301 în credit pentru fiecare material](images/cpr_15_nota_consum.png)

![Nota de obținere ①, cu 345 în debit și 711 în credit, 1.500,00 lei](images/cpr_16_nota_obtinere.png)

Cei 1.500,00 lei sunt materialele de 1.200,00 lei și manopera de 300,00 lei (5 ore × 60,00 lei). Costul unei bucăți este 150,00 lei.

Cei 300,00 lei nu apar pe o linie separată. Cheltuiala reală cu salariile se înregistrează din statul de plată (641 = 421), așa cum arată [Import note salarii](../contabilitate/import-note-salarii.md). Comparați periodic orele × tariful cu salariile directe ale secției. Dacă diferența este mare, corectați tariful, altfel stocul de produse finite este evaluat greșit.

## 5. Verificați descărcarea la vânzare

Ieșirea produsului finit din gestiune se înregistrează la postarea facturii de client, nu la livrare. În exemplu, vindeți 4 bucăți cu 250,00 lei bucata, plus TVA.

- Deschideți factura, pagina **Elemente jurnal**.
- Verificați linia 345 ① și linia 711 ②: 711 = 345, 4 × 150,00 = 600,00 lei.

![Factura de client, cu liniile 345 și 711 de 600,00 lei](images/cpr_17_factura.png)

Venitul din vânzare este separat, pe 7015 (1.000,00 lei). Câștigul celor 4 bucăți este 400,00 lei.

:::{warning}
Dacă livrați în decembrie și facturați în ianuarie, produsele rămân în 345 la 31 decembrie, deși au plecat din depozit. Pentru livrările nefacturate, înregistrați la sfârșitul lunii venitul (418 = 7015, plus TVA) și descărcarea (711 = 345), pe baza avizelor (OMFP 1802/2014, pct. 310). Stornați-le la facturare.
:::

## 6. Verificați consumul peste rețetă

Dacă în comandă consumați altă cantitate decât cea din lista de materiale, la **Produce** apare fereastra **Avertisment de consum**. **Confirmă** păstrează cantitatea consumată, iar **Actualizează cantitățile și validează** revine la cea din rețetă.

În exemplu, o comandă de 2 bucăți a folosit 5 plăci în loc de 4 ①, iar lucrul a durat o oră. Consumul este 290,00 lei (601 = 301), iar produsele intră în stoc cu 350,00 lei (345 = 711), adică 175,00 lei bucata.

![Comanda de 2 bucăți, cu 4 plăci de consumat și 5 consumate](images/cpr_18_peste_reteta.png)

:::{warning}
Odoo pune în costul produsului tot ce s-a consumat. Pierderile peste limitele normal admise nu se includ însă în costul stocului, ci rămân cheltuială a perioadei (OMFP 1802/2014, pct. 79). Dacă placa în plus este o astfel de pierdere, scoateți valoarea ei din cost:
:::

- Deschideți **Inventar → Raportare → Analiză mișcări** și treceți pe vizualizarea listă.
- Bifați mișcarea prin care produsul finit a intrat în stoc din comanda respectivă.
- Apăsați **Acțiuni → Ajustează evaluarea**.
- La **Valoare nouă**, treceți costul fără pierdere, aici 300,00 lei. Apăsați **Salvează**.
- Păstrați motivul într-o notă justificativă: Odoo înlocuiește textul de la **Descriere**.

Nota 345 = 711 devine 300,00 lei, iar consumul rămâne 290,00 lei pe 601. Faceți ajustarea înainte de a vinde produsele și înainte de blocarea lunii. Verificați și ajustarea TVA pentru pierderile peste norma proprie de consum (Codul fiscal, art. 304, și normele lui).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Comanda terminată nu are nicio notă. | Categoria are evaluare periodică. Verificați **Evaluare stocuri**. |
| Consumul apare pe 607. | Categoria materialului nu are contul 601. Completați-l pentru comenzile următoare; notele postate se corectează separat. |
| Consumul și obținerea folosesc același cont. | Goliți **Costul producției** de pe locația de producție. |
| Comanda nu este gata la sfârșitul lunii. | Urmați [Producția în curs la închiderea lunii](productia-in-curs.md). |

## Articole conexe

- [Producția în curs la închiderea lunii](productia-in-curs.md)
- [Comenzi de producție](comenzi-de-productie.md)
- [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md)
- [Gestionare comenzi de dezmembrare](gestionare-comenzi-de-dezmembrare.md)
- [Categorii de produse](../inventar/categorii-de-produse.md)
