# Comandă online în calitate de client

Acesta este drumul unui client prin magazinul online, fără cont. La final vedeți unde găsește vânzătorul comanda.

## Înainte de a începe

- Aplicațiile **Pagină web** și **eCommerce** sunt instalate.
- Produsele sunt publicate. Vedeți [Adăugare și publicare produse](adaugare-si-publicare-produse.md).
- Metoda de plată **Transfer bancar** și metoda de livrare sunt publicate.
- Contul bancar al firmei este adăugat în jurnalul de bancă, înainte de publicarea metodei de plată.
- Pentru a testa ca vizitator, deconectați-vă sau folosiți o fereastră privată.

## 1. Deschideți magazinul

- Pe site, apăsați **Magazin**.
- Selectați un produs.

![Magazinul cu meniul Magazin și un produs selectat](images/cmd1_magazin.png)

## 2. Adăugați produsul în coș

- Stabiliți cantitatea cu butoanele de plus și minus.
- Apăsați **Adaugă în coș**.

![Pagina produsului, cu cantitatea 2 și butonul Adaugă în coș](images/cmd2_produs.png)

## 3. Verificați coșul

- Deschideți coșul cu pictograma din antet.
- Verificați produsele și totalul.
- Apăsați **Finalizare comanda**.

![Coșul cu două scaune și butonul Finalizare comanda](images/cmd3_cos.png)

## 4. Completați adresa

- Completați **Numele dumneavoastră**, **Email**, **Telefon**, **Stradă și număr**.
- Completați **Localitate**, **Cod poștal**, **Țară** și **Județ**.
- Pentru o firmă, completați și **Numele companiei** și **TVA**.
- Apăsați **Confirmă**.

![Formularul de adresă completat, cu butonul Confirmă](images/cmd4_adresa.png)

Clientul cu cont poate apăsa **Autentificare**.

## 5. Alegeți livrarea

- Selectați metoda de livrare.
- Verificați adresa de livrare și de facturare.
- Apăsați **Confirmă**.

![Pasul de livrare, cu metoda Livrare standard și butonul Confirmă](images/cmd5_livrare.png)

## 6. Plătiți

- Selectați **Transfer bancar**.
- Apăsați **Achită acum**.

![Pasul de plată, cu Transfer bancar și butonul Achită acum](images/cmd6_plata.png)

Odoo afișează mesajul de mulțumire, datele pentru transfer și referința plății (**Comunicare**). Clientul face transferul în banca lui și trece referința în detaliile plății.

![Pagina de mulțumire, cu datele pentru transfer și referința de plată](images/cmd7_confirmare.png)

În exemplu, lista **Conturi bancare** este goală, pentru că firma de probă nu are cont bancar în jurnal.

## 7. Vânzătorul preia comanda

- Deschideți **Pagină web → eCommerce → Comenzi → Comenzi neplătite**.
- Apăsați comanda.

![Lista comenzilor neplătite, cu comanda clientului](images/cmd8_comenzi.png)

Comanda este în starea **Ofertă trimisă**, pentru că plata prin transfer nu este încă verificată.

- Verificați în extrasul bancar că banii au intrat.
- Apăsați **Confirmă**.

![Comanda de pe site, cu butonul Confirmă](images/cmd9_oferta.png)

- Apăsați **Livrare** și validați transferul.

![Comanda confirmată, cu butonul Livrare](images/cmd10_comanda.png)

:::{important}
La validare, Odoo poate cere confirmarea unui SMS către client. Trimiteți-l numai dacă vreți acest lucru.
:::

:::{warning}
Banii încasați înainte de livrare sunt un avans. Emiteți factura cel târziu în ziua de 15 a lunii următoare încasării, chiar dacă marfa nu a fost livrată. Recomandat: emiteți-o imediat după încasare.
:::

TVA se datorează pentru perioada încasării, dacă firma nu aplică regimul special de scutire. Întrebați contabilul.

Pentru factură și încasare, vedeți capitolul **Vânzări**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul de adăugare în coș lipsește. | Verificați că produsul este publicat și are preț. |
| Plata nu apare în lista metodelor. | Verificați că metoda de plată este publicată. |
| Datele pentru transfer lipsesc. | În metoda **Transfer bancar**, completați mesajul cu contul firmei. |
| Banii nu au intrat. | Nu confirmați comanda. Contactați clientul sau anulați comanda. |

**Proces:** WB003
