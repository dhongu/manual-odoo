# Livrare directă de la furnizor la client

La livrarea directă, furnizorul trimite marfa direct clientului, fără să treacă prin depozitul dumneavoastră. Odoo leagă comanda clientului de comanda către furnizor și înregistrează livrarea într-un singur transfer.

## Înainte de a începe

- În **Achiziții → Configurare → Setări** este activată opțiunea **Livrare directă**.
- Produsul are bifa **Achiziții** și un furnizor în pagina **Achiziții** a fișei.
- Ați stabilit cu furnizorul cine întocmește documentele de transport și cine obține codul UIT, dacă transportul se declară în RO e-Transport.

## 1. Pregătiți produsul

- Deschideți fișa produsului, pagina **Inventar**.
- La **Rute** ①, bifați **Livrare directă**, ca marfa să nu treacă prin depozit.

![Fișa produsului, cu ruta Livrare directă bifată](images/dir_01_ruta.png)

- În pagina **Achiziții**, verificați furnizorul și prețul ①, deoarece Odoo le preia pe cererea de ofertă.

![Furnizorul produsului, cu prețul și termenul de livrare](images/dir_02_furnizor.png)

Dacă doar uneori livrați direct, lăsați produsul fără rută și selectați ruta pe linia ofertei, în coloana **Rute**.

## 2. Confirmați comanda clientului

- Creați oferta și verificați **Adresă livrare**, deoarece furnizorul va trimite marfa acolo.
- Verificați adresa de livrare a clientului, apoi apăsați **Confirmă**.

Odoo creează o cerere de ofertă către furnizor, pe care o deschideți din butonul inteligent **Achiziții** ①.

![Comanda de vânzare confirmată, cu butonul Achiziții](images/dir_03_comanda.png)

## 3. Comandați la furnizor

- Deschideți cererea și verificați că **Adresa de livrare** ① este cea a clientului.
- Verificați cantitatea și prețul stabilite cu furnizorul, apoi apăsați **Confirmă comanda**.

![Comanda către furnizor, cu adresa de livrare a clientului](images/dir_04_cerere.png)

## 4. Înregistrați livrarea

Transferul pornește de la furnizor și ajunge direct la client, deci nu schimbă cantitățile din depozit.

- După ce clientul a primit marfa, deschideți comanda de vânzare și apăsați **Livrare directă**.
- Verificați furnizorul ① și cantitățile, apoi apăsați **Validează** ②.

![Transferul de la furnizor la client, pregătit pentru validare](images/dir_05_transfer.png)

Cereți clientului sau curierului o confirmare de primire, deoarece dumneavoastră nu vedeți marfa. Validați livrarea în aceeași lună în care clientul a primit marfa. Dacă luna s-a încheiat, anunțați contabilul.

Comanda de vânzare ① arată acum cantitatea livrată ②, iar comanda de achiziție arată aceeași cantitate ca primită.

![Comanda de vânzare, cu livrarea directă validată și cantitatea livrată](images/dir_06_livrat.png)

## 5. Înregistrați cele două facturi

- Pe comanda de achiziție, înregistrați factura furnizorului după ce o primiți.
- Pe comanda de vânzare, apăsați **Crează factura** și confirmați factura clientului.

Verificați că ambele facturi au aceeași cantitate. Dacă una rămâne neînregistrată la sfârșitul lunii, anunțați contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ruta **Livrare directă** nu apare pe produs. | Verificați opțiunea din setările aplicației **Achiziții**. |
| Furnizorul livrează doar o parte. | Validați cantitatea primită de client și creați o comandă restantă pentru rest. |
| Clientul schimbă adresa după confirmare. | Modificați **Adresa de livrare** pe comanda de achiziție și pe transfer, apoi anunțați furnizorul. |
| Clientul returnează marfa. | Stabiliți întâi dacă marfa ajunge la dumneavoastră sau la furnizor, apoi folosiți butonul **Retur** de pe transfer. |
| Clientul sau furnizorul este din altă țară. | Locul livrării schimbă regimul de TVA, deci cereți contabilului să verifice taxele înainte de facturare. |

## Articole conexe

- [Vânzare de produse făcute la comandă (MTO)](vanzare-de-produse-facute-la-comanda-mto.md)
- [Aprovizionare la comandă (MTO)](../achizitii/aprovizionare-la-comanda-mto.md)

**Proces:** VZ017
