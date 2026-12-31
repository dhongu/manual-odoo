# Aprovizionare la comandă (MTO)

La aprovizionarea la comandă (MTO), Odoo creează o cerere de ofertă către furnizor când confirmați comanda de vânzare. Cererea se creează și dacă aveți deja produsul în stoc.

Articolul descrie produsele cumpărate. Fluxul folosește aplicațiile **Vânzări**, **Achiziții**, **Inventar** și **Contabilitate**.

## Înainte de a începe

- Ruta **Reaprovizionare la comandă (MTO)** este activă. Administratorul o activează o singură dată.
- Produsul are bifa **Achiziții** și cel puțin un furnizor în pagina **Achiziții**.
- Produsul este urmărit în stoc.

## 1. Alegeți unde puneți ruta

**Pe produs**, dacă produsul se cumpără mereu la comandă:

- Deschideți fișa produsului, pagina **Inventar**.
- La **Rute**, bifați **Reaprovizionare la comandă (MTO)** și salvați.

![Fișa produsului cu ruta MTO bifată](images/ac007_01_ruta_pe_produs.png)

**Pe linia comenzii**, dacă doar uneori cumpărați la comandă:

- Lăsați produsul fără ruta MTO.
- Pe comanda de vânzare, apăsați pictograma de coloane din antetul liniilor și bifați **Rute**.
- Pe linia produsului, selectați **Reaprovizionare la comandă (MTO)**.

![Ofertă cu coloana Rute și ruta MTO pe linie](images/ac007_02_ruta_pe_linie.png)

Fără rută, comanda creează doar livrarea din stoc.

## 2. Confirmați comanda de vânzare

- Creați oferta pentru client și apăsați **Confirmă**.

Odoo creează livrarea și o cerere de ofertă. Comanda afișează butoanele inteligente **Livrare** și **Achiziții**.

![Comanda de vânzare confirmată, cu butoanele Livrare și Achiziții](images/ac007_03_comanda_vanzare.png)

## 3. Trimiteți și confirmați cererea de ofertă

- Apăsați butonul inteligent **Achiziții**.
- Verificați furnizorul, cantitatea, prețul și data de sosire.
- Apăsați **Trimiteți CdO**, apoi **Confirmă comanda**.

Odoo nu trimite și nu confirmă cererea singur.

![Cererea de ofertă creată din comanda de vânzare](images/ac007_04_cerere_de_oferta.png)

## 4. Recepționați marfa

- Pe comanda de achiziție, apăsați **Primire** și apoi **Validează**.

Recepția are **Document sursă** comanda de vânzare.

![Recepția validată, legată de comanda de vânzare](images/ac007_05_receptie.png)

## 5. Livrați clientului

- Deschideți comanda de vânzare și apăsați **Livrare**.
- Apăsați **Validează**.

![Livrarea către client, în starea Pregătit](images/ac007_06_livrare.png)

## 6. Facturați clientul

- Pe comanda de vânzare, apăsați **Crează factura**, selectați **Factură normală** și apăsați **Creează ciornă**.
- Apăsați **Confirmă** pe factură.

Factura furnizorului se înregistrează ca în articolul [Achiziție integrală produse stocabile](achizitie-integrala-produse-stocabile.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La confirmare apare mesajul **Nu a fost găsită nicio regulă care să se reumple…** | Produsul nu are furnizor. Adăugați un furnizor în pagina **Achiziții**. |
| Termenul limită al cererii de ofertă este în trecut. | Termenul de livrare al furnizorului depășește data promisă clientului. Anunțați clientul sau schimbați data. |
| Cumpărați deși aveți produsul în stoc. | Scoateți ruta MTO de pe produs și puneți-o doar pe liniile care au nevoie. |
| Livrarea așteaptă. | Validați întâi recepția de la furnizor. |

**Proces:** AC007
