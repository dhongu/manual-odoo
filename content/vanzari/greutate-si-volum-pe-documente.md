# Greutatea și volumul pe comenzi și facturi

Transportatorul, depozitul sau clientul cer adesea greutatea mărfii. Odoo o calculează din datele produselor: cantitatea de pe linie înmulțită cu valoarea de pe produs. Rezultatul este o estimare și nu înlocuiește cântărirea.

Articolul descrie două funcții, care pot fi active separat:

- **Totalurile pe document**: greutatea brută și netă se salvează pe comenzi și facturi și se pot corecta.
- **Detaliile pe documentul tipărit**: oferta și factura arată greutatea și volumul pe fiecare linie și în total.

Dacă un ecran din articol lipsește din baza dumneavoastră, funcția respectivă nu este activată.

## Înainte de a începe

Setările de mai jos se fac o singură dată, de către administrator.

1. Verificați unitățile în **Setări → Configurări generale**, blocul **Unități de măsură**, câmpurile **Masă** și **Volum**.
2. Deschideți **Vânzări → Configurare → Setări** și găsiți blocul **Greutăți pe documente**.
3. Bifați opțiunile de care aveți nevoie și salvați.

![Setările Vânzări, blocul Greutăți pe documente](images/gvd_07_setari_greutati.png)

| Opțiune | Efect | Implicit |
|---|---|---|
| **Greutăți pe oferte** | Oferta și comanda tipărite arată greutățile și volumul. | bifată |
| **Greutăți pe facturi** | Factura către client arată greutățile și volumul. | nebifată |
| **Doar greutatea brută** | Documentul tipărit arată numai greutatea brută, pe linie și în total. | nebifată |
| **Copiază greutățile pe toate variantele** | Valorile de pe produs ajung și la variante, inclusiv la cele create la cerere. | nebifată |

Primele trei opțiuni se aplică pe compania activă. Ultima se aplică pentru toate companiile.

## 1. Completați greutățile pe produse

- În **Vânzări → Produse → Produse**, deschideți produsul.
- Deschideți pagina **Inventar**, grupul **Logistică**.
- Completați **Masă**, **Greutate netă** și **Volum**.

![Fișa produsului, pagina Inventar, grupul Logistică: Masă, Greutate netă și Volum](images/gvd_06_produs_logistica.png)

**Masă** este greutatea brută a unei unități de produs. Pe documentele tipărite apare cu numele **Greutate brută**. Scrieți **Greutate netă** în kilograme, fiindcă Odoo nu o convertește.

La produsele cu mai multe variante, completați **Greutate netă** pe fiecare variantă, din butonul **Variante**. **Masă** și **Volum** scrise pe produs se copiază pe toate variantele și le înlocuiesc valorile.

În exemplul de mai jos, adezivul are 25,5 kg brut și 25 kg net. Chitul are 5,2 kg brut și 5 kg net.

## 2. Verificați greutatea pe comanda de vânzare

- În **Vânzări → Comenzi → Oferte**, creați o ofertă și adăugați produsele.
- Deschideți pagina **Weight**, din partea de jos a formularului.

Câmpurile **Greutate brută** și **Greutate netă** arată totalul tuturor liniilor cu produs. Secțiunile și notele nu intră în calcul. Greutatea brută este exprimată în kilograme. Numele paginii rămâne în engleză.

Pentru 10 saci de adeziv și 4 bucăți de chit, totalul este 275,80 kg brut și 270,00 kg net.

![Oferta cu pagina Weight deschisă: greutate brută 275,80 și greutate netă 270,00](images/gvd_01_comanda_vanzare_greutate.png)

Totalurile se recalculează când schimbați produsul, cantitatea sau unitatea de măsură, și când adăugați sau ștergeți linii. Dacă linia are altă unitate, Odoo convertește întâi cantitatea în unitatea produsului.

Pentru greutatea brută a fiecărei linii, afișați coloana opțională **Greutate brută**, din selectorul de coloane al liniilor.

![Liniile ofertei, cu coloana Greutate brută](images/gvd_08_coloana_greutate.png)

## 3. Corectați greutatea după cântărire

- În pagina **Weight**, scrieți valoarea reală în **Greutate brută** sau **Greutate netă**.
- Salvați documentul.

![Greutatea brută corectată manual la 340,00, iar greutatea netă rămasă la 270,00](images/gvd_03_corectie_manuala.png)

Corecția se pierde la următoarea modificare a liniilor. Faceți corecția după ce liniile sunt definitive.

Corecția rămâne doar pe comandă. Ea nu se copiază pe factură și nu schimbă oferta tipărită.

## 4. Trimiteți sau tipăriți oferta

- La o ofertă, apăsați **Trimite** sau **Descarcă**.
- La o comandă confirmată, deschideți meniul **⋮** de lângă număr și alegeți **Cotație / Comandă**, sub **Tipăriți**.

Cu opțiunea **Greutăți pe oferte** bifată, sub fiecare produs apar **Greutate netă**, **Greutate brută** și **Volum**. Sub sume apar **Greutate netă totală**, **Greutate brută totală** și **Volum total**. Valorile sunt marcate **(valori estimate)**.

![Oferta tipărită, cu greutățile sub linii și totalurile](images/gvd_09_oferta_tiparita.png)

Greutățile apar în documentul PDF, nu și pe pagina ofertei din portal. Pașii vânzării sunt descriși în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## 5. Verificați greutatea pe comanda de achiziție

- În aplicația **Achiziții**, deschideți cererea de ofertă sau comanda.
- Deschideți pagina **Weight**.

Câmpurile se calculează și se corectează la fel ca la vânzare.

![Cerere de ofertă cu pagina Weight: greutate brută 1.124,00 și greutate netă 1.100,00](images/gvd_04_comanda_achizitie_greutate.png)

## 6. Verificați greutatea pe factură

- Deschideți factura de client sau de furnizor.
- Deschideți pagina **Alte informații**.

Sub **Poziție fiscală** apar **Greutate brută**, **Greutate netă** și **Greutatea ambalajului**. Primele două se calculează din liniile facturii. **Greutatea ambalajului** se completează manual, nu intră în total și nu se tipărește.

Puteți corecta valorile manual, după ce ați terminat de modificat factura.

![Pagina Alte informații a facturii, cu cele trei câmpuri de greutate](images/gvd_05_factura_alte_informatii.png)

## 7. Tipăriți factura

- Deschideți factura de client confirmată.
- Apăsați **Tipăriți**.

Ce apare pe factura tipărită depinde de funcțiile active.

**Totalurile pe document** se tipăresc sub comunicarea de plată, cu textele în engleză **Gross weight** și **New weight**. **New weight** este greutatea netă. Valorile nu au unitate de măsură.

Acest bloc apare pe factura de client care are comunicare de plată și greutate brută diferită de zero. Nu apare pe nota de credit către client.

![Factura tipărită, cu Gross weight 275,80 și New weight 270,00](images/gvd_02_factura_totaluri.png)

**Detaliile pe linie** apar cu opțiunea **Greutăți pe facturi** bifată, ca la ofertă. Se aplică și notelor de credit către clienți. Ele folosesc datele produsului, nu valorile corectate din **Alte informații**.

![Factura tipărită, cu greutăți pe linii și totaluri](images/gvd_10_factura_detalii_linii.png)

Dacă ambele funcții sunt active, factura arată greutatea de două ori: o dată sub comunicarea de plată și o dată sub sume. Pentru a evita asta, lăsați nebifată opțiunea **Greutăți pe facturi**. Păstrați-o bifată doar dacă aveți nevoie de detaliile pe linie și de volum.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Greutățile sunt zero. | Completați produsul. Apoi schimbați cantitatea unei linii și reveniți la valoarea inițială. |
| Ați schimbat greutatea pe produs, iar totalul documentului este cel vechi. | Totalul salvat se recalculează doar la modificarea liniilor. Modificați o linie sau corectați manual. |
| Factura este confirmată și totalul este greșit. | Corectați valorile manual, în **Alte informații**. |
| Documentul tipărit din nou arată alte valori pe linii. | Detaliile pe linie folosesc greutatea actuală a produsului, nu pe cea de la data documentului. |
| O factură deja trimisă nu se schimbă după modificarea opțiunilor. | Odoo păstrează documentul salvat la prima trimitere. |
| O linie tipărită nu are greutăți. | Produsul nu are masă, greutate netă sau volum. Cu **Doar greutatea brută**, contează numai **Masă**. |
| Nu vedeți greutățile pe factura tipărită detaliat. | Verificați **Greutăți pe facturi** pe compania facturii. Facturile cu linii grupate nu arată detaliile. |
| Nu vedeți pagina **Inventar** pe produs. | Produsul nu trebuie să fie serviciu sau combo. Cereți dreptul **Operator** în Inventar. |
| O variantă creată la cerere nu are greutate. | Bifați **Copiază greutățile pe toate variantele** înainte de a crea variante noi. |
