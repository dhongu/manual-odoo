# Comandă online în calitate de client

Acesta este drumul unui client prin magazinul online, fără cont. La final vedeți unde găsește vânzătorul comanda.

## Înainte de a începe

- Aplicațiile **Pagină web** și **eCommerce** sunt instalate.
- Produsele sunt publicate. Vedeți [Adăugare și publicare produse](adaugare-si-publicare-produse.md).
- Metoda de plată **Transfer bancar** este publicată, iar metoda de livrare este configurată.
- Pentru a testa ca vizitator, deconectați-vă din meniul cu numele dumneavoastră, cu **Deconectare**.

## 1. Deschideți magazinul

- Pe site, apăsați **Magazin**.
- Selectați un produs.

![Magazinul cu meniul Magazin și un produs selectat](images/cmd_01_magazin.png)

## 2. Adăugați produsul în coș

- Stabiliți cantitatea cu butoanele de plus și minus.
- Apăsați **Adaugă în coș**.

![Pagina produsului, cu cantitatea 2 și butonul Adaugă în coș](images/cmd_02_produs.png)

## 3. Verificați coșul

- Deschideți coșul cu pictograma din antet.
- Verificați produsele și totalul.
- Apăsați **Finalizare comanda**.

![Coșul cu două scaune și butonul Finalizare comanda](images/cmd_03_cos.png)

## 4. Completați adresa

- Completați **Nume**, **Email**, **Telefon**, **Țară**, adresa și județul.
- Pentru o firmă, completați și **Companie** și **TVA**.
- Apăsați **Confirmă**.

Dacă verificarea numărului de telefon este instalată, Odoo rescrie numărul în format internațional. Un număr nevalid este semnalat.

![Formularul de adresă completat, cu butonul Confirmă](images/cmd_04_adresa.png)

Clientul cu cont poate apăsa **Autentificare**.

## 5. Alegeți livrarea

- Selectați metoda de livrare.
- Verificați adresa de livrare și de facturare.
- Apăsați **Confirmă**.

![Pasul de livrare, cu metoda Livrare standard și butonul Confirmă](images/cmd_05_livrare.png)

## 6. Plătiți

- Selectați **Transfer bancar**.
- Apăsați butonul de plată, **Plătește acum**.

Textul butonului este configurabil și poate apărea în engleză, **Pay now**.

![Pasul de plată, cu Transfer bancar și butonul Plătește acum](images/cmd_06_plata.png)

Odoo afișează mesajul de mulțumire, suma și referința plății. Clientul face transferul în banca lui și trece referința în detaliile plății.

![Pagina de mulțumire, cu valoarea comenzii și referința de plată](images/cmd_07_confirmare.png)

## 7. Vânzătorul preia comanda

- Deschideți **Pagină web → eCommerce → Comenzi**.
- Apăsați **A confirma**.

![Lista comenzilor de pe site, cu cele de confirmat](images/cmd_08_de_confirmat.png)

Comanda este în starea **Ofertă trimisă**, pentru că plata prin transfer nu este încă verificată.

- Verificați în extrasul bancar că banii au intrat.
- Deschideți comanda și apăsați **Confirmă**.

![Comanda de pe site, cu butonul Confirmă](images/cmd_09_comanda.png)

- Apăsați **Livrare** și validați transferul.

:::{important}
La validare, Odoo poate cere confirmarea unui SMS către client. Apăsați **Confirmă** doar dacă vreți să îl trimiteți.
:::

Pentru factură și încasare, vedeți [Încasarea comenzilor de vânzare](../vanzari/incasarea-comenzilor.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul de adăugare în coș lipsește. | Verificați că produsul este publicat și are preț. |
| Plata nu apare în lista metodelor. | Verificați că metoda de plată este publicată. |
| Banii nu au intrat. | Nu confirmați comanda. Contactați clientul sau anulați comanda. |

**Proces:** WB003
