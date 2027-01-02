# NIR, aviz de însoțire și alte documente de gestiune și transport

Fiecare mișcare de stoc din Odoo are un document care se poate tipări: nota de intrare-recepție (NIR), avizul, bonul de consum sau nota de transfer. Datele se iau din recepție sau din livrare, deci documentul este corect numai dacă operațiunea este completată corect.

## Înainte de a începe

- Datele companiei sunt complete, deoarece apar în antet (vedeți [Configurarea inițială a companiei](../administrare/configurare-initiala.md)).
- Aveți dreptul de operator în aplicația **Inventar**.
- Pentru livrările cu aviz, contabilul și echipa de implementare au completat contul de facturi de întocmit (418) pe companie.
- Documentele românești de stoc sunt instalate. Dacă lipsesc din meniul de tipărire, discutați cu echipa de implementare.

## 1. Alegeți documentul potrivit

| Ce faceți | Documentul | De unde îl tipăriți |
|---|---|---|
| Trimiteți o ofertă sau o proformă | Ofertă, factură proformă | din oferta de vânzare |
| Primiți marfă de la furnizor | NIR | din recepție |
| Livrați marfă înainte de factură | Aviz de însoțire a mărfii | din livrare |
| Dați materiale în consum | Bon de consum | din transferul de consum |
| Mutați marfă între gestiuni din aceeași incintă | Notă de transfer | din transferul intern |
| Mutați marfă între adrese diferite | Aviz, pe care scrieți mențiunea „Fără factură” | din transfer |
| Facturați și încasați | Factură, chitanță | din factură, respectiv din plată |

## 2. Alegeți opțiunile de tipărire

- Deschideți **Inventar → Configurare → Setări** și găsiți secțiunea **Documente de stoc (România)**.
- Bifați **Afișare TVA în NIR** dacă vreți și coloanele de taxe pe NIR.
- Bifați **Afișare bănci în rapoartele de stoc** dacă vreți conturile bancare pe documente.
- Apăsați **Salvează**, pentru ca documentele tipărite de acum înainte să folosească opțiunile alese.

![Secțiunea Documente de stoc cu afișarea TVA și a băncilor](images/doc_06_setari.png)

## 3. Tipăriți NIR-ul

NIR-ul preia din comanda de achiziție numărul facturii sau al avizului primit, de aceea completați-l înainte de recepție.

- Pe comanda de achiziție, completați referința furnizorului cu numărul și data documentului primit.
- Deschideți recepția și introduceți cantitățile primite efectiv, apoi validați-o.
- Pe pagina **Informații suplimentare**, completați **Delegat** ② și **Mijloc transport** ③, dacă le cunoașteți.
- Apăsați **Tipăriți** ①, butonul care alege singur NIR-ul la o recepție și avizul la o livrare.

![Recepția validată cu butonul Tipăriți, delegatul și mijlocul de transport](images/doc_01_receptie.png)

- Verificați furnizorul, numărul documentului primit, cantitățile și prețurile, apoi dați documentul la semnat.

![NIR-ul tipărit, cu documentul furnizorului, produsele și totalurile](images/doc_02_nir.png)

## 4. Tipăriți avizul de însoțire

Avizul însoțește marfa pe drum atunci când factura se emite mai târziu. Factura se emite cel târziu în a 15-a zi a lunii următoare livrării.

TVA se datorează, de regulă, pentru luna livrării, chiar dacă factura se emite luna următoare. La sfârșitul lunii, dați contabilului lista avizelor nefacturate.

- Deschideți livrarea și bifați **Aviz** înainte de validare. Bifa schimbă titlul documentului și modul în care se înregistrează livrarea.
- Completați delegatul și mijlocul de transport pe pagina **Informații suplimentare**, deoarece avizul le preia de acolo.
- Validați livrarea, apoi apăsați ⋮ ① și deschideți meniul **Tipăriți**.
- Alegeți **Aviz** ② sau **Aviz cu preț**, după cum trebuie să apară valorile.

![Meniul de tipărire al unei livrări, cu documentele disponibile](images/doc_03_meniu.png)

![Avizul cu preț, cu delegatul și mijlocul de transport](images/doc_04_aviz.png)

Dacă firma livrează mereu pe bază de aviz, bifați **România - Este aviz** pe tipul operațiunii de livrare. Livrările noi vor avea atunci bifa pusă.

:::{important}
Avizul nu înlocuiește codul UIT din e-Transport, acolo unde legea îl cere. Contabilul vă spune pentru ce transporturi este obligatoriu.
:::

## 5. Tipăriți bonul de consum și nota de transfer

- Deschideți transferul validat, apăsați ⋮ și alegeți **Tipăriți**.
- Alegeți **Bon de Consum** pentru materialele date în consum.
- Alegeți **Notă de Transfer** pentru marfa mutată între gestiuni. Același document iese și din butonul **Tipăriți** al transferului.

Verificați prețul și valoarea pe primul bon tipărit, deoarece pot apărea cu minus sau cu 0,00. Dacă le vedeți așa, discutați cu echipa de implementare înainte de a folosi bonul ca document contabil.

## 6. Tipăriți proforma, factura și chitanța

- Pe ofertă, apăsați **Trimite factura PRO FORMA**. Butonul apare numai dacă opțiunea pentru proforme este activată în setările aplicației **Vânzări**.
- Pe factura confirmată, apăsați **Tipăriți** pentru a obține documentul în format PDF.
- Pentru chitanță, deschideți plata în numerar, apăsați ⋮ și alegeți **Tipăriți**, apoi **Chitanță**.

Factura proformă nu este document fiscal și nu se înregistrează în contabilitate. Pentru clienții firme din România, factura valabilă este cea transmisă în RO e-Factura, iar PDF-ul este doar o copie.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Pe NIR lipsește numărul documentului primit | Referința furnizorului nu era completată pe comandă. Completați-o și cereți ajutor dacă recepția este deja validată. |
| Cantitatea primită diferă de cea de pe factură | Introduceți în recepție cantitatea reală. Diferența o lămuriți cu furnizorul. |
| Gestiunea este ținută la preț de vânzare | Alegeți **Recepție cu preț de vânzare** din meniul de tipărire. |
| Documentul trebuie numerotat doar la cerere | Pe tipul operațiunii se completează **Secvență la cerere**. Pe document apare apoi butonul **Alocă număr**. |
| La validarea livrării apare mesajul „Lipsește contul de debit la generarea mutării contabile …” | Lipsește contul 418 de pe companie sau un cont de pe categoria produsului. Anunțați contabilul. |
| Documentul iese cu titlul „Livrare” | Bifa **Aviz** nu era pusă pe livrare. |

## Articole conexe

- [Achiziție produse stocabile cu recepție pe bază de aviz](../achizitii/achizitie-produse-stocabile-cu-receptie-pe-baza-de-aviz.md)
- [Bon de consum](bon-de-consum.md)
- [Transferuri interne de stoc](transferuri-interne-de-stoc.md)
- [Formular de ofertă: tipărire](../vanzari/formular-de-oferta-tiparire.md)

**Proces:** PB015
