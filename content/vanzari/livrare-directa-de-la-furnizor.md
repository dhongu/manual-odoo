# Livrare directă de la furnizor la client

La livrarea directă, furnizorul trimite marfa direct clientului dumneavoastră. Marfa nu ajunge în depozitul dumneavoastră. Articolul este pentru cei care lucrează în vânzări, achiziții și gestiune.

Confirmați comanda de vânzare, iar Odoo creează cererea de ofertă către furnizor. Dacă marfa trebuie să treacă prin depozit, urmați articolul [Vânzare de produse făcute la comandă (MTO)](vanzare-de-produse-facute-la-comanda-mto.md).

## Ce face Odoo standard și ce aveți în plus

| Funcție | De unde vine |
|---|---|
| Ruta **Livrare directă**, cererea de ofertă automată și transferul de la furnizor la client. | Odoo standard |
| Câmpul **Adresa de livrare** de pe comanda de achiziție. | Odoo standard |
| Câmpul **Livrare la** pe transferuri și coloana din lista de transferuri. | Extensia Terrabit |
| Avertismentul când cumpărați mai scump decât vindeți. | Extensia Terrabit |

## Înainte de a începe

Aveți nevoie de drepturi în **Vânzări**, **Achiziții** și **Inventar**.

### Activați livrarea directă

Faceți această setare o singură dată:

- Deschideți **Inventar → Configurare → Setări**.
- În secțiunea **Logistică**, bifați **Livrare directă**.
- Apăsați **Salvează**.

![Setările Inventar, cu opțiunea Livrare directă bifată în secțiunea Logistică](images/ldd_05_setare_livrare_directa.png)

### Pregătiți produsul

- Produsul are tipul **Bunuri**.
- Produsul are bifate opțiunile **Vânzări** și **Achiziții**, sub nume.
- În pagina **Inventar** a produsului, la **Rute**, bifați **Livrare directă**.
- În pagina **Achiziții**, adăugați furnizorul și completați **Preț unitar**.

Nu bifați și **Reaprovizionare la comandă (MTO)**. Ruta **Livrare directă** creează singură cererea de ofertă.

![Pagina Inventar a produsului, cu ruta Livrare directă bifată](images/ldd_06_produs_ruta_livrare_directa.png)

### Pregătiți adresa de livrare

Dacă marfa merge la altă adresă decât cea a clientului, adăugați adresa în fișa clientului. Câmpul **Adresă livrare** apare pe comandă doar cu opțiunea **Adresele clientului** activă. Opțiunea se află în setările aplicației de facturare, în secțiunea **Facturi clienți**.

## 1. Creați comanda de vânzare

- Creați oferta ca în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).
- În câmpul **Adresă livrare**, alegeți adresa unde trebuie să ajungă marfa.
- Adăugați produsul cu livrare directă.
- Apăsați **Confirmă**.

Odoo creează cererea de ofertă către furnizor și afișează butonul **Achiziții**. Butonul **Livrare directă** apare după ce confirmați achiziția.

![Comanda de vânzare cu adresa de livrare și butoanele Livrare directă și Achiziții, după confirmarea achiziției](images/ldd_01_comanda_vanzare_adresa_livrare.png)

## 2. Verificați cererea de ofertă și prețul

- Pe comanda de vânzare, apăsați butonul **Achiziții**.
- Verificați furnizorul, cantitatea și **Preț unitar**.
- Verificați **Adresa de livrare**. Odoo o preia din comanda de vânzare.

Câmpul **Livrare la** de pe comanda de achiziție arată tipul de operațiune, **Dropship**. Nu arată adresa clientului.

Dacă prețul de achiziție depășește prețul de vânzare, sub butoane apare un chenar galben. Comparația se face fără TVA, pentru fiecare linie. Textul chenarului începe cu „Următoarele produse au prețul de achiziție mai mare decât prețul de vânzare”.

Pe fiecare rând vedeți produsul, apoi:

- **Achiziție**: prețul de achiziție;
- **Vânzare**: prețul de vânzare;
- **Diferență**: diferența dintre ele.

![Comanda de achiziție cu chenarul galben de avertizare și prețul unitar mai mare decât cel de vânzare](images/ldd_02_avertisment_pret_achizitie.png)

Verificați dacă diferența este reală. Negociați prețul cu furnizorul sau stabiliți alt preț de vânzare cu responsabilul de vânzări. Avertismentul nu blochează confirmarea. El dispare când prețul de achiziție nu mai depășește prețul de vânzare.

## 3. Confirmați achiziția

- Pentru a trimite cererea furnizorului, apăsați **Trimiteți CdO**. Pasul este opțional.
- Apăsați **Confirmă comanda**.

Odoo creează transferul de livrare directă și afișează butonul **Livrare directă**.

## 4. Verificați unde ajunge marfa

- Pe comanda de achiziție, apăsați butonul **Livrare directă**.

În câmpul **Contact** apare furnizorul. În câmpul **Livrare la** apare adresa de livrare din comanda de vânzare.

![Transferul de livrare directă în starea Pregătit, cu furnizorul în Contact și clientul în Livrare la](images/ldd_03_transfer_livrare_la.png)

Pentru mai multe livrări, deschideți **Inventar → Operații → Transferuri → Livrări directe**. Coloana **Livrare la** arată destinația fiecărui transfer.

![Lista Livrări directe cu coloana Livrare la](images/ldd_04_lista_transferuri_livrare_la.png)

## 5. Validați livrarea

Faceți acest pas după ce furnizorul confirmă că a livrat marfa.

- Deschideți transferul.
- Verificați coloana **Cantitate**.
- Apăsați **Validează**.

Marfa circulă cu avizul sau factura furnizorului. Cumpărătorul este firma dumneavoastră, iar locul livrării este adresa clientului. Cereți furnizorului să nu lase prețul de achiziție la client.

Confirmați cu contabilul dacă transportul se declară în RO e-Transport și cine face declarația.

Transferul trece în starea **Efectuat**. Cantitatea apare ca livrată pe comanda de vânzare și ca primită pe comanda de achiziție.

![Comanda de vânzare după validarea livrării directe, cu coloana Livrat completată](images/ldd_07_comanda_livrat.png)

## 6. Înregistrați facturile

- Pe comanda de vânzare, apăsați **Crează factura** și continuați ca la livrarea integrală.
- Pe comanda de achiziție, apăsați **Încarcă factură** pentru factura furnizorului.

Înregistrați ambele facturi în luna livrării. Dacă factura furnizorului nu a sosit până la sfârșitul lunii, anunțați contabilul.

:::{important}
Dacă furnizorul sau clientul este din afara României, întrebați contabilul despre TVA înainte de facturare.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul nu are un furnizor valabil. | Comanda se confirmă, dar Odoo nu creează cererea de ofertă. În istoricul comenzii apare „Niciun furnizor nu a fost găsit pentru reaprovizionare”. Completați furnizorul pe produs. Apoi, pe comandă, apăsați **Anulează**, **Transformă în ofertă** și **Confirmă**. Faceți așa doar dacă nimic din comandă nu este încă livrat sau comandat la furnizor. |
| Aveți stoc, dar Odoo creează totuși o cerere de ofertă. | Aceasta este regula rutei: marfa vine de la furnizor, indiferent de stoc. |
| Aveți mai multe comenzi pentru același furnizor. | Odoo creează o cerere de ofertă separată pentru fiecare comandă de vânzare. |
| Vreți livrare directă doar pentru o comandă. | Activați **Trasee în mai mulți pași** în setările aplicației Inventar. Alegeți **Livrare directă** în coloana **Rute** a liniei, înainte de confirmare. |
| Avertismentul apare, deși vânzarea nu este în pierdere. | Comparația nu ține cont de unitatea de măsură, monedă și reducere. Verificați manual marja. |
| Avertismentul nu apare. | El apare doar pe cererile create din comenzi de vânzare, nu pe cele create manual. |
| Clientul returnează marfa. | Deschideți transferul validat și apăsați **Retur**. Completați cantitățile în coloana **Necesar** și apăsați **Validează**. După validarea returului, cantitatea livrată și cea primită scad. Emiteți nota de credit către client și cereți furnizorului factura de retur. |
| Anulați comanda de vânzare după confirmarea achiziției. | Transferul de livrare directă nevalidat se anulează. Comanda de achiziție rămâne, cu o activitate de avertizare. Anunțați furnizorul și anulați-o manual. |
| Anulați comanda de vânzare înainte de confirmarea achiziției. | Odoo nu vă avertizează pe cererea de ofertă. Anulați și cererea, manual. |
| Apare **Eroare acces** când deschideți comanda de achiziție. | Cereți administratorului și drepturi de vânzări sau de inventar. |

**Proces:** VZ017
