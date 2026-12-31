# Vânzare de produse făcute la comandă (MTO)

Acest articol descrie vânzarea unui produs pe care îl cumpărați de la furnizor doar după comanda clientului. La confirmarea comenzii, Odoo creează automat o cerere de ofertă către furnizor.

Dacă fabricați produsul, Odoo creează o comandă de producție.

Fluxul folosește aplicațiile **Vânzări**, **Achiziții**, **Inventar** și **Contabilitate**. Oferta, livrarea și factura sunt ca în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

Aveți drepturi în **Vânzări**, **Achiziții** și **Inventar**.

### Activați ruta

Ruta este dezactivată implicit. O activați o singură dată:

- Deschideți **Inventar → Configurare → Setări**.
- În secțiunea **Logistică**, bifați **Reaprovizionare la comandă (MTO)** și salvați.

![Setările de inventar, cu Reaprovizionare la comandă (MTO) încadrat](images/vz020_01_setari.png)

### Pregătiți produsul

- Produsul are tipul **Bunuri**, opțiunea **Urmărește stocul** bifată și opțiunea **Achiziții** bifată sub nume.
- În pagina **Inventar**, la **Rute**, bifați **Reaprovizionare la comandă (MTO)**.

![Pagina Inventar a produsului, cu ruta MTO și opțiunea Achiziții încadrate](images/vz020_02_ruta.png)

- În pagina **Achiziții**, adăugați o linie cu furnizorul și prețul unitar.

![Pagina Achiziții a produsului, cu furnizorul, prețul și termenul de livrare](images/vz020_03_furnizor.png)

## 1. Creați și confirmați comanda

- În **Vânzări**, apăsați **Nou(ă)**, selectați clientul și adăugați produsul.
- Apăsați **Confirmă** după ce clientul acceptă oferta.

În partea de sus apar două butoane:

- **Livrare**: livrarea către client, care așteaptă marfa;
- **Achiziții**: cererea de ofertă creată pentru comandă.

![Comanda confirmată, cu butoanele Livrare și Achiziții încadrate](images/vz020_04_confirmata.png)

## 2. Confirmați achiziția

- Apăsați butonul **Achiziții**. Odoo deschide cererea de ofertă.
- Verificați furnizorul, cantitatea și prețul.
- Apăsați **Confirmă comanda**.

![Cererea de ofertă, cu furnizorul, linia și butonul Confirmă comanda încadrate](images/vz020_05_cerere.png)

Pentru a trimite cererea furnizorului, apăsați **Trimiteți CdO**. Pasul este opțional. Documentul trece în starea **Comandă de achiziție**.

## 3. Recepționați marfa

Faceți acest pas după ce marfa ajunge în depozit.

- Pe comanda de achiziție, apăsați **Recepție**.

![Comanda de achiziție confirmată, cu butonul Recepție încadrat](images/vz020_06_comanda_achizitie.png)

- Verificați coloana **Cantitate** și apăsați **Validează**.

![Recepția în starea Pregătit, cu linia și butonul Validează încadrate](images/vz020_07_receptie.png)

Recepția trece în starea **Efectuat**. Livrarea către client trece în starea **Pregătit**.

## 4. Livrați și facturați

- Reveniți la comanda de vânzare, apăsați **Livrare** și apoi **Validează**.

![Livrarea către client în starea Pregătit, cu butonul Validează încadrat](images/vz020_08_livrare.png)

- În comandă, apăsați **Crează factura**, selectați **Factură normală** și apăsați **Creează ciornă**.
- Verificați factura și apăsați **Confirmă**.

## Dacă fabricați produsul

Această variantă folosește aplicația **Producție** și înlocuiește furnizorul și pașii 2 și 3.

- Bifați pe produs ruta **Reaprovizionare la comandă (MTO)**. Produsul nu are nevoie de furnizor.
- Deschideți **Producție → Produse → Liste de materiale** și apăsați **Nou(ă)**.
- Selectați produsul, lăsați **Tip LdM** pe **Fabrică acest produs** și adăugați componentele.

![Lista de materiale, cu produsul, tipul și componenta încadrate](images/vz020_09_lista_materiale.png)

- Confirmați comanda de vânzare. În partea de sus apar **Livrare** și **Producție**.

![Comanda confirmată, cu butoanele Livrare și Producție încadrate](images/vz020_10_productie.png)

- Apăsați **Producție**. Odoo deschide comanda de producție, în starea **Confirmat**.
- Verificați **Stare componente**. După fabricare, apăsați **Produce tot**.

![Comanda de producție, cu Stare componente și butonul Produce tot încadrate](images/vz020_11_comanda_productie.png)

Comanda de producție trece în starea **Efectuat**, iar livrarea în **Pregătit**. Continuați cu pasul 4.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Opțiunea MTO nu apare la **Rute**. | Activați ruta din setările de inventar. |
| La confirmare apare un mesaj că nu a fost găsită nicio regulă. | Adăugați un furnizor sau o listă de materiale, apoi confirmați din nou. |
| Produsul are stoc, dar Odoo creează totuși o cerere de ofertă. | Aceasta este regula rutei: Odoo cumpără pentru fiecare comandă. |
| Anulați comanda de vânzare. | Cererea de ofertă nu se anulează singură. Anulați cererea manual. |

**Proces:** VZ020
