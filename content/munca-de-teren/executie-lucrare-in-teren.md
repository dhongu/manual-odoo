# Execuție lucrare în teren

Pe Odoo 20, munca de teren se face din aplicația **Planificare** (setarea **Munca de teren**). Intervenția păstrează timpul, produsele, fișa de lucru și semnătura clientului.

## Înainte de a începe

- Intervenția are client și este publicată (**Programat**).
- Tehnicianul are depozit de vehicul (vedeți [Gestionare produse tehnicieni](gestionare-produse-tehnicieni.md)).

## 1. Deschideți planificarea dumneavoastră

- Deschideți **Planificare → Planificare → Ale mele → Planificare**.
- Apăsați pe intervenție. Implicit vedeți **Turele Mele**, de la data curentă.

![Planificarea mea, cu intervenția de astăzi](images/tex_01_planificarea_mea.png)

## 2. Porniți lucrarea

- Apăsați **Pornește**, când plecați de la depozit sau când ajungeți la client, după regula firmei.

Starea devine **În desfășurare** și ora de început se modifică în ora curentă.

![Intervenție programată cu butonul Pornește](images/tex_02_porneste.png)

## 3. Adăugați produsele folosite

- Apăsați **Produse** și adăugați materialele (vedeți [Gestionare produse tehnicieni](gestionare-produse-tehnicieni.md)).

## 4. Completați fișa de lucru

- În pagina **Fișă de lucru**, bifați și completați câmpurile, apoi salvați.

![Fișa de lucru completată](images/tex_04_fisa_de_lucru.png)

## 5. Finalizați intervenția

:::{warning}
**Completat** validează livrarea produselor și generează nota contabilă. Verificați cantitățile înainte.
:::

- Apăsați **Completat** imediat când terminați.

![Intervenție în desfășurare cu butonul Completat](images/tex_05_completat.png)

Odoo calculează **Timp Alocat** din intervalul de la **Pornește** la **Completat**, după programul de lucru. Apoi creează fișa de pontaj pentru fiecare tehnician, rotunjită la 15 minute.

Cu mai mulți tehnicieni, fiecare primește o fișă de pontaj cu aceeași durată. Nu mai este nevoie ca fiecare să pornească separat.

## 6. Semnați raportul cu clientul

Semnați după **Completat**, ca raportul să cuprindă și orele.

:::{warning}
Semnarea trimite automat clientului raportul semnat, prin e-mail. Verificați adresa și datele înainte.
:::

- Apăsați **Semnează raportul** pe intervenție. Se deschide raportul clientului.

![Intervenție finalizată cu butonul Semnează raportul](images/tex_06_semneaza_raportul.png)

- Apăsați din nou **Semnează raportul** și dați telefonul clientului.
- Clientul alege **Desenați** (sau **Încarcă**) și apasă **Semnează raportul**.

![Fereastra de semnătură cu Desenați și Semnează raportul](images/tex_07_semnatura.png)

- Apăsați **Înapoi la schimb**.

Butonul apare când intervenția are produse, ore sau o fișă de lucru completată.

## 7. Trimiteți raportul fără semnătură (opțional)

- Apăsați pictograma ⋮ și selectați **Trimite raport**.

![Meniul de acțiuni cu Trimite raport](images/tex_08_trimite_raport.png)

- Verificați destinatarul și fișierul atașat, apoi apăsați **Trimite**.

Raportul cuprinde fișa de lucru, materialele, orele și semnătura, dacă există. **Previzualizare client** arată ce vede clientul.

## 8. Facturați

Factura o creează utilizatorii cu drept de facturare. Deschideți comanda de vânzare din butonul **Comandă de vânzare** de pe intervenție.

- Verificați coloana **Livrat**, apoi apăsați **Crează factura**.

![Comanda cu orele și produsele livrate și butonul Crează factura](images/tex_09_comanda.png)

- Apăsați **Creează ciornă**. Verificați liniile, apoi apăsați **Confirmă**. **Confirmă** postează factura.

![Factura în ciornă cu serviciul și produsul](images/tex_10_factura.png)

| Operațiune observată | Notă contabilă |
|---|---|
| Descărcarea produsului | 607 = 371 |
| Factura | 4111 = 704 (servicii), 4111 = 707 (marfă), 4111 = 4427 (TVA 21%) |

Notele sunt pentru piese facturate separat. Pentru piese incluse în prețul serviciului sau folosite în garanție, stabiliți conturile cu contabilul.

Facturați în aceeași lună cu lucrarea. Dacă factura rămâne pentru luna următoare, anunțați contabilul: venitul se înregistrează prin contul 418.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați apăsat **Pornește** sau **Completat** cu întârziere. | Orele pot fi greșite. Corectați-le din **Înregistrat** înainte de facturare. |
| Intervenția este **În garanție**. | Odoo pune prețul 0 pe comandă. Piesele se scad totuși din stoc la **Completat**. Bifați **În garanție** înainte de facturare și păstrați documentele garanției. |
| Orele depășesc oferta. | Verificați **Livrat** pe comandă. Factura urmează orele lucrate. |
| Intervenția nu are comandă de vânzare. | La **Completat**, Odoo creează una. Serviciul vine din **Serviciu de facturat** de pe angajat, altfel din serviciul implicit pe pontaj. |
| Clientul nu este de față. | Trimiteți raportul cu **Trimite raport**, după **Completat**. |
| Clientul semnează înainte de **Completat**. | Butonul apare și atunci, dar raportul semnat nu conține orele. |

**Proces:** FS003
