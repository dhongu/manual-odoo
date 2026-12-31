# Vânzare de produse făcute la comandă (MTO)

Acest articol descrie vânzarea unui produs pe care îl cumpărați de la furnizor doar după comanda clientului. Când confirmați comanda de vânzare, Odoo creează automat o cerere de ofertă către furnizor.

Dacă fabricați produsul, Odoo creează o comandă de producție. Diferențele sunt în secțiunea **Dacă fabricați produsul**.

Fluxul folosește aplicațiile **Vânzări**, **Achiziții**, **Inventar** și **Contabilitate**. Pașii de ofertă, livrare și facturare sunt cei din articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

Aveți nevoie de drepturi în **Vânzări**, **Achiziții** și **Inventar**.

### Activați ruta de reaprovizionare la comandă

Ruta este dezactivată implicit. Activați ruta o singură dată:

- Deschideți **Inventar → Configurare → Setări**.
- În secțiunea **Logistică**, bifați **Reaprovizionare la comandă (MTO)**.
- Apăsați **Salvează**.

![Setările aplicației Inventar, cu opțiunea Reaprovizionare la comandă (MTO) bifată în secțiunea Logistică](images/vz020_00_setare_reaprovizionare_la_comanda.png)

### Pregătiți produsul

- Produsul are tipul **Bunuri** și opțiunea **Urmărește stocul** bifată.
- Produsul are bifate opțiunile **Vânzări** și **Achiziții**, sub nume.
- Deschideți pagina **Inventar** din fișa produsului. La **Rute**, bifați **Reaprovizionare la comandă (MTO)**.

![Pagina Inventar a produsului, cu ruta Reaprovizionare la comandă (MTO) bifată](images/vz020_02_rute_produs.png)

- Deschideți pagina **Achiziții** din fișa produsului.
- Adăugați o linie cu furnizorul și completați **Preț unitar**.

![Pagina Achiziții a produsului, cu furnizorul, prețul și termenul de livrare](images/vz020_02_furnizor_produs.png)

Nu aveți de bifat o rută de cumpărare pe produs. Odoo folosește cumpărarea deoarece produsul are un furnizor.

## 1. Creați oferta

- Deschideți aplicația **Vânzări** și apăsați **Nou(ă)**.
- Selectați clientul în câmpul **Client**.

![Oferta nouă, cu clientul selectat și fără linii](images/vz020_01_creare_comanda_de_vanzare.png)

## 2. Adăugați produsul

- În pagina **Linii comandă**, apăsați **Adaugă linie**.
- Scrieți codul sau numele produsului în coloana **Descriere** și selectați produsul.
- Completați coloana **Cantitate**.

![Oferta cu o linie pentru produsul făcut la comandă, în cantitate de 3 bucăți](images/vz020_02_adaugare_produs_mto.png)

Pentru a trimite oferta clientului, apăsați **Trimite**.

## 3. Confirmați comanda

- Apăsați **Confirmă** după ce clientul acceptă oferta.

Oferta trece în starea **Comandă de vânzare**. În partea de sus apar două butoane:

- **Livrare**: livrarea către client, care așteaptă marfa de la furnizor;
- **Achiziții**: cererea de ofertă creată pentru această comandă.

![Comanda de vânzare confirmată, cu butoanele Livrare și Achiziții](images/vz020_03_confirmare_comanda_de_vanzare.png)

## 4. Confirmați achiziția

- Pe comanda de vânzare, apăsați butonul **Achiziții**. Odoo deschide cererea de ofertă.
- Verificați furnizorul, cantitatea și prețul. Odoo le completează din comandă și din fișa produsului.

Butonul **Vânzare** din partea de sus vă duce la comanda de vânzare de la care a pornit cererea.

![Cererea de ofertă creată automat, cu furnizorul, produsul și butonul Vânzare](images/vz020_04_achizitie_generata.png)

- Pentru a trimite cererea furnizorului, apăsați **Trimiteți CdO**. Pasul este opțional.
- Apăsați **Confirmă comanda**.

Documentul trece în starea **Comandă de achiziție**. Odoo creează recepția și afișează butonul **Recepție**.

![Comanda de achiziție confirmată, cu butoanele Recepție și Vânzare](images/vz020_04_achizitie_confirmata.png)

## 5. Recepționați marfa

Faceți acest pas după ce marfa ajunge în depozit.

- Pe comanda de achiziție, apăsați **Primire**. Odoo deschide recepția.
- Verificați coloana **Cantitate**.
- Apăsați **Validează**.

![Recepția de la furnizor, în starea Pregătit, cu butonul Validează](images/vz020_04_realizare_aprovizionare.png)

Recepția trece în starea **Efectuat**. Livrarea către client trece în starea **Pregătit**.

## 6. Livrați către client

- Reveniți la comanda de vânzare și apăsați butonul **Livrare**.
- Verificați cantitățile și apăsați **Validează**.

![Livrarea către client, în starea Pregătit, după recepția mărfii](images/vz020_05_livrare_catre_client.png)

Livrarea trece în starea **Efectuat**.

## 7. Creați și confirmați factura

- Reveniți la comanda de vânzare și apăsați **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

![Factura de client confirmată, în starea Postat](images/vz020_06_creare_si_confirmare_factura.png)

Factura trece în starea **Postat**.

## Dacă fabricați produsul

Această variantă folosește aplicația **Producție**. Înlocuiește furnizorul din pregătirea produsului și pașii 4 și 5.

### Pregătiți lista de materiale

- Pe produs, bifați ruta **Reaprovizionare la comandă (MTO)**, ca mai sus. Produsul nu are nevoie de furnizor.
- Deschideți **Producție → Produse → Liste de materiale** și apăsați **Nou(ă)**.
- Selectați produsul în câmpul **Produs**.
- La **Tip LdM**, lăsați **Fabrică acest produs**.
- În pagina **Componente**, adăugați materialele și cantitățile, apoi salvați.

![Lista de materiale a mesei, cu trei plăci de lemn în pagina Componente](images/vz020_07_lista_de_materiale.png)

### Produceți pentru comandă

- Confirmați comanda de vânzare. În partea de sus apar butoanele **Livrare** și **Producție**.
- Apăsați **Producție**. Odoo deschide comanda de producție, în starea **Confirmat**.
- Verificați cantitatea și câmpul **Stare componente**.
- După ce ați fabricat produsele, apăsați **Produce**.

![Comanda de producție pentru două mese, cu componentele disponibile și butonul Produce](images/vz020_08_comanda_de_productie.png)

Comanda de producție trece în starea **Efectuat**, iar livrarea către client trece în starea **Pregătit**. Continuați cu pasul 6.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Opțiunea **Reaprovizionare la comandă (MTO)** nu apare la **Rute**. | Activați ruta din **Inventar → Configurare → Setări**. |
| La confirmare apare un mesaj care începe cu „Nu a fost găsită nicio regulă”. | Adăugați un furnizor în pagina **Achiziții** a produsului sau o listă de materiale, dacă îl fabricați. Apoi confirmați din nou. |
| Produsul are stoc, dar Odoo creează totuși o cerere de ofertă. | Aceasta este regula rutei: Odoo cumpără pentru fiecare comandă, indiferent de stoc. |
| Aveți mai multe comenzi de vânzare pentru același furnizor. | Odoo creează o cerere separată pentru fiecare comandă, dacă furnizorul are **Grupare RFQ** pe **La comandă**. |
| **Termenul limită al comenzii** apare cu roșu pe cererea de ofertă. | Termenul a trecut deja. Verificați cu furnizorul data de sosire și anunțați clientul. |
| Anulați comanda de vânzare. | Cererea de ofertă nu se anulează singură. Odoo adaugă pe ea o activitate de avertizare. Anulați cererea manual. |

**Proces:** VZ020
