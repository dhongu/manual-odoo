# Facturarea din livrări și loturi

Acest articol descrie facturarea direct din documentele de depozit. Factura conține cantitățile livrate sau recepționate prin transferul ales, nu toată comanda.

Articolul se adresează celor care facturează și celor care lucrează în depozit. Facturarea se face manual, cu un buton, sau automat.

Pentru vânzarea cu o singură livrare, vedeți articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

- Pe produs, alegeți **Politică de facturare** = **Cantități livrate**.
- Pentru achiziții, alegeți pe produs **Politică control** = **Pe cantitățile primite**.
- Pentru loturi, deschideți **Inventar → Configurare → Setări** și bifați **Transferuri batch, val și cluster**.
- Pentru facturarea automată, configurați tipurile de operații, ca mai jos.

### Configurarea facturării automate (opțional)

- Deschideți **Inventar → Configurare → Tipuri operații** și alegeți tipul, de exemplu **Livrări**.
- Bifați **Creează automat factura**.
- La **Momentul facturării**, alegeți **La validare** sau **Programat**.
- Bifați **Postează automat factura**, dacă facturile clienților trebuie confirmate automat.

![Tipul de operație Livrări, cu facturarea automată configurată la validare](images/fdl_auto_01_tip_operatie_facturare_automata.png)

Cu **La validare**, factura se creează imediat ce apăsați **Validează** pe transfer. Cu **Programat**, Odoo facturează transferurile o dată pe zi, cel mult 100 la o rulare.

:::{warning}
TVA se datorează în luna livrării, chiar dacă factura are data din luna următoare. La sfârșit de lună, facturați toate livrările înainte de închidere sau anunțați contabilul.
:::

Confirmarea nu înseamnă transmitere. Verificați separat transmiterea în RO e-Factura. Termenul legal este de 5 zile lucrătoare de la emitere, dar nu mai târziu de 5 zile lucrătoare de la termenul-limită de emitere a facturii.

Facturile și notele de credit ale furnizorilor rămân întotdeauna în ciornă. Un retur urmează setările tipului de retur, de regulă **Recepții**.

## 1. Găsiți livrările de facturat

- Deschideți **Inventar → Operații → Transferuri → Livrări**.
- În căutare, alegeți filtrul **De facturat**.

Emiteți factura cel târziu în ziua de 15 a lunii următoare livrării. Dacă marfa pleacă fără factură, tipăriți avizul de însoțire.

![Lista Livrări cu filtrul De facturat](images/fdl_01_livrari_de_facturat.png)

Lista arată livrările validate care nu sunt facturate sau sunt facturate parțial.

## 2. Facturați o livrare

- Deschideți livrarea, în starea **Efectuat**.
- Verificați cantitățile din coloana **Cantitate**.
- Apăsați **Facturează**.

![Livrarea validată, cu butonul Facturează](images/fdl_02_livrare_buton_factura.png)

- În fereastra **Creează factură/facturi**, lăsați **Factură normală**.
- Apăsați **Creează ciornă**.

![Fereastra de facturare deschisă din livrare](images/fdl_03_asistent_facturare.png)

- Verificați factura și apăsați **Confirmă**.

Nu alegeți aici **Plată în avans**: marfa este deja livrată, deci se facturează integral. Dacă ați ales-o din greșeală, livrarea rămâne **De facturat**. Ștergeți ciorna și facturați livrarea cu **Factură normală**.

![Factura clientului creată din livrare, cu cantitățile livrate](images/fdl_04_factura_din_livrare.png)

Factura conține doar produsele livrării, cu cantitățile livrate. Pe livrare, în pagina **Informații suplimentare**, câmpul **Factura** arată documentul emis. Bifa **De facturat** dispare.

Pentru mai multe livrări, bifați-le în listă și alegeți **Acțiuni → Creează factură vânzare**. Când livrările vin din comenzi diferite, verificați opțiunea **Facturare consolidată**.

## 3. Livrări parțiale și facturi parțiale

La o livrare parțială, apăsați **Validează** și alegeți **Creați restanță**. Facturați livrarea validată doar cu ce a plecat. Livrarea restantă se facturează separat, după ce o validați.

La livrări parțiale, verificați **Data livrării** pe factură.

![Livrarea restantă, în starea Pregătit, fără bifa De facturat](images/fdl_13_comanda_restanta.png)

Vedeți și articolul [Comandă de vânzare - livrare cu restanță](comanda-de-vanzare-livrare-cu-restanta.md).

O livrare acoperită doar în parte de o factură rămâne **De facturat**. Butonul **Facturează** rămâne disponibil pentru rest.

![Livrare facturată parțial, cu factura legată și bifa De facturat](images/fdl_06_livrare_facturata_partial.png)

## 4. Facturați un lot de transferuri

- Deschideți **Inventar → Operații → Locuri de munca → Transferuri în lot**.
- Deschideți lotul, în starea **Efectuat**.
- Apăsați **Facturează**.

![Lotul efectuat, cu butonul Facturează](images/fdl_09_lot_buton_factura.png)

Odoo facturează împreună transferurile lotului care nu sunt facturate integral. La un lot de livrări, se deschide fereastra de facturare de la pasul 2.

La un lot de recepții, completați întâi **Nr. factură furnizor** pe fiecare recepție.

## 5. Facturați o recepție

- Deschideți **Inventar → Operații → Transferuri → Recepții**.
- Deschideți recepția validată a comenzii de achiziție.
- La recepție, întocmiți NIR-ul când este obligatoriu. Factura nu îl înlocuiește.
- Completați **Nr. factură furnizor**.
- Apăsați **Factură**.

![Recepția cu numărul facturii furnizorului și butonul Factură](images/fdl_07_receptie_numar_factura.png)

Odoo creează factura furnizorului în ciornă, cu cantitățile recepționate. Numărul furnizorului ajunge pe comanda de achiziție, ca **Referință furnizor**.

- Completați **Data facturii**.
- Verificați **Referință factură**. Odoo o completează cu numărul de pe recepție.

![Factura furnizorului creată din recepție, cu Referință factură completată](images/fdl_08_factura_furnizor.png)

- Apăsați **Confirmă**.

Nu confirmați factura furnizorului înainte să primiți documentul. Dacă nu sosește până la închiderea lunii, anunțați contabilul.

Marfa se înregistrează atunci ca recepție cu factură nesosită.

Pentru mai multe recepții, bifați-le în listă și alegeți **Acțiuni → Creează factură furnizor**.

## 6. Urmăriți facturarea automată

Cu facturarea automată, nu apăsați niciun buton de facturare. La recepții, completați **Nr. factură furnizor** înainte de validare. Odoo îl preia în **Referință factură**.

Pe transfer, câmpul **Facturare automată** arată **De facturat**, **Facturat** sau **Eșuat**.

![Livrare facturată automat la validare](images/fdl_auto_02_livrare_facturata_la_validare.png)

Dacă facturarea eșuează, transferul rămâne **Efectuat**, iar motivul apare sus, pe fond roșu.

![Recepție cu facturarea automată eșuată](images/fdl_auto_05_receptie_facturare_esuata.png)

- Remediați cauza indicată.
- Apăsați **Reîncearcă facturarea**.

Transferurile eșuate nu se reîncearcă singure. Le găsiți în **Livrări** sau **Recepții**, cu filtrul **Facturare automată eșuată**.

![Lista Recepții cu filtrul Facturare automată eșuată](images/fdl_auto_06_lista_facturare_esuata.png)

Filtrul **De facturat automat** arată transferurile care așteaptă rularea programată.

## 7. Facturați un retur

- Pe livrarea facturată, apăsați **Retur**. Odoo deschide returul în ciornă, cu cantitatea zero.
- Completați cantitățile returnate în coloana **Necesar**. Pentru toată livrarea, apăsați **Retur toate**.
- Apăsați **Validează**.
- Pe returul validat, apăsați **Facturează**.
- Apăsați **Creează ciornă**.
- Adăugați pe nota de credit numărul și data facturii inițiale, de exemplu în descrierea liniei. Odoo nu le completează singur.
- Apăsați **Confirmă**.

![Returul validat, cu bifa De facturat și butonul Facturează](images/fdl_11_retur_de_facturat.png)

Odoo creează o notă de credit cu cantitatea returnată. Returul validat îl găsiți în lista **Recepții**.

![Nota de credit creată din retur, cu cele 2 bucăți returnate](images/fdl_12_nota_credit_retur.png)

Folosiți butonul de pe retur, nu **Notă credit** din factură. Nota de credit făcută din factură nu actualizează returul.

## Facturați după cantitatea comandată

Pe comanda de vânzare, în pagina **Alte informații**, bifați **Facturează cantitatea comandată**. Facturile făcute din comandă folosesc atunci cantitatea comandată. Factura făcută dintr-un transfer păstrează cantitatea transferului.

Dacă facturați înainte de livrare, TVA se datorează de la data facturii. Venitul se înregistrează la livrare, deci anunțați contabilul.

![Comanda de vânzare cu opțiunea Facturează cantitatea comandată](images/fdl_10_comanda_facturare_fortata.png)

## Cazuri speciale

| Situația sau mesajul | Ce faceți |
|---|---|
| „Nu puteți factura transferuri neconfirmate” | Validați transferul, apoi facturați. |
| „Completați nr. factură furnizor” | Completați numărul pe recepție. |
| „Recepțiile selectate sunt deja facturate” | Verificați factura existentă. Nu creați alta. |
| „Transferurile selectate nu mai au nimic de facturat” | Verificați facturile comenzii. La un retur deja creditat, facturați doar livrarea de înlocuire. |
| „Nu puteți factura loturi neconfirmate” | Validați lotul. |
| „Nu puteți factura împreună loturi de livrare și de recepție.” | Facturați loturile separat. |
| „Nu puteți modifica această linie” sau „Nu puteți șterge linii” | Anulați factura și refaceți-o din transferurile corecte. Doar dacă factura nu a fost transmisă clientului sau în RO e-Factura. Altfel, emiteți o notă de credit și o factură nouă. |
| „Nu se poate crea o factură. Nu sunt articole disponibile pentru facturare” | Verificați facturile comenzii și **Politica de facturare** a produsului. |
| Ați anulat sau ați șters factura | Transferul redevine **De facturat**. Îl puteți factura din nou. Nu anulați și nu ștergeți o factură transmisă. |
| Ați micșorat cantitatea pe o factură creată din comandă | Aduceți factura în ciornă. Apăsați **Anulează**, **Resetare la Ciornă**, apoi **Confirmă**. Doar dacă factura nu a fost transmisă clientului sau în RO e-Factura. Altfel, emiteți o notă de credit și o factură nouă. |
| Recepție facturată deja din comanda de achiziție, apoi eșec automat | Alegeți factura la **Factura**, debifați **De facturat**, apoi apăsați **Reîncearcă facturarea**. |
| Retur și livrare de înlocuire | Nu le facturați împreună. Facturați doar livrarea de înlocuire. |
| Retur făcut înainte de facturare | Cantitatea returnată se scade din factura livrării. |
| Transfer intern | Nu se facturează. |
