# Retur produse stocabile

Un retur are loc când clientul trimite înapoi produse cumpărate, de exemplu pentru că sunt deteriorate sau defecte. Primiți marfa în stoc și apoi corectați factura printr-o notă de credit.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**. Dacă firma urmărește motivele retururilor, notați și motivul pe comandă.

## Înainte de a începe

- Comanda de vânzare este confirmată, livrarea este în starea **Efectuat**, iar factura este în starea **Postat**.
- Pașii comenzii, ai livrării și ai facturii sunt în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).
- Produsul din exemplu are **Politica de facturare** pe **Cantități livrate**.
- Pentru motivul returului, firma are funcția de motive de retur instalată în Odoo.

În exemplu, clientul a primit 5 rafturi și returnează 2.

## 1. Deschideți aplicația Vânzări

- Deschideți aplicația **Vânzări**.

![Lista de oferte din aplicația Vânzări](images/vz004_01_accesare_modul_vanzari.png)

## 2. Găsiți comanda de vânzare

- Deschideți **Comenzi → Comenzi**.
- Căutați comanda după numărul ei sau după client.
- Deschideți comanda.

![Lista de comenzi filtrată după numărul comenzii](images/vz004_02_identificare_si_accesare_comanda_de_vanzare.png)

## 3. Deschideți livrarea

- Apăsați butonul **Livrare** din partea de sus a comenzii.

![Comanda confirmată, livrată și facturată, cu butonul Livrare](images/vz004_03_accesare_livrare.png)

Odoo deschide livrarea în starea **Efectuat**.

## 4. Porniți returul

- Apăsați **Retur** pe livrare.

![Livrarea validată, cu butonul Retur](images/vz004_04_accesare_buton_retur.png)

Odoo creează direct un transfer de retur în starea **Ciornă**. Returul este o recepție, iar **Document sursă** arată livrarea de la care a pornit.

## 5. Completați cantitățile returnate

- În coloana **Necesar**, introduceți cantitatea primită înapoi, pentru fiecare produs.
- Ștergeți liniile produselor pe care clientul nu le returnează.
- Salvați.

Pentru a returna tot ce s-a livrat, apăsați **Retur toate**. Pentru a aduce toate cantitățile la zero, apăsați **Golește**.

![Transferul de retur în starea Ciornă, cu cantitatea 2 în coloana Necesar și butoanele Golește și Retur toate](images/vz004_05_actualizare_cantitate_de_retur.png)

Dacă folosiți locații de stocare, puteți alege în câmpul **Locația destinație** unde intră marfa.

## 6. Validați returul

- Verificați produsele și cantitățile primite.
- Apăsați **Validează**.

Returul trece în starea **Efectuat**. Odoo adaugă produsele în stoc și scade cantitatea din coloana **Livrat** a comenzii.

Pentru marfa vândută în anul anterior, anunțați contabilul înainte de închiderea anului.

![Returul validat, în starea Efectuat, cu butonul Schimb](images/vz004_06_validare_retur.png)

## 7. Alegeți motivul returului

Acest pas apare numai dacă firma folosește motivele de retur. Motivul nu creează documente și nu schimbă factura.

- Deschideți comanda de vânzare.
- În pagina **Alte informații**, grupul **Vânzări**, selectați **Motiv retur**.
- Salvați.

La prima alegere, Odoo reține data în **Data motiv retur**. Dacă schimbați apoi motivul, data rămâne cea de la prima alegere.

![Comanda, pagina Alte informații, cu lista câmpului Motiv retur](images/vz004_12_motiv_retur.png)

Lista motivelor este la **Vânzări → Configurare → Cauze de retur**, vizibilă pentru administratorul de vânzări. Acolo puteți adăuga motive, le puteți ordona sau le puteți dezactiva. Un motiv dezactivat rămâne pe comenzile vechi.

![Lista Cauze de retur](images/vz004_11_cauze_de_retur.png)

## 8. Creați nota de credit

- Deschideți comanda de vânzare.
- Apăsați **Crează factura**.
- Selectați **Factură normală**.

![Fereastra de creare a facturii din comanda cu retur](images/vz004_07_creare_factura_nota_credit_client.png)

- Apăsați **Creează ciornă**.

Odoo calculează diferența dintre cantitatea livrată și cea facturată. Rezultatul este o **Notă credit client** în starea **Ciornă**, pentru cantitatea returnată.

**Varianta din factură.** Puteți porni nota de credit și din factura clientului:

- Deschideți factura și apăsați **Notă credit**.
- Completați **Motiv afișat pe nota de credit**, dacă este cazul.
- Verificați **Jurnal**.
- În **Dată Inversare**, introduceți data curentă, nu data facturii inițiale.
- Apăsați **Inversare**.

![Fereastra Notă credit deschisă din factura clientului](images/vz004_10_varianta_nota_credit_din_factura.png)

Nota de credit preia toate liniile facturii. La un retur parțial, modificați cantitățile în ciornă. Folosiți o singură variantă pentru același retur, ca să nu corectați de două ori.

## 9. Confirmați nota de credit

Nota de credit este o factură cu valori negative. Ea păstrează cota de TVA de pe factura inițială.

:::{important}
Emiteți nota în luna returului, cel târziu până în a 15-a zi a lunii următoare. Transmiteți nota în e-Factura în cel mult 5 zile lucrătoare de la emitere.
:::

- Verificați clientul, liniile, cantitățile și taxele.
- Apăsați **Confirmă**.

Nota de credit trece în starea **Postat** și primește numărul definitiv. Ea apare pe comandă, în butonul **Facturi**.

![Nota de credit în starea Postat, pentru 2 bucăți](images/vz004_08_confirmare_factura_nota_credit_client.png)

Dacă sub total apare **Debit nealocat**, apăsați **Adaugă** lângă factura comenzii, pentru a lega cele două documente.

Dacă firma folosește motivele de retur, câmpul **Valoare retur** de pe comandă arată totalul notelor de credit, cu TVA, în moneda firmei.

- Valoarea se calculează o dată pe zi, nu în momentul confirmării.
- Calculul include comenzile din ultimele 365 de zile care au motiv de retur.
- Dacă o notă de credit cuprinde mai multe comenzi, fiecare comandă primește doar valoarea liniilor ei.
- Valoarea este informativă și nu creează documente.

![Comanda, cu Valoare retur și butonul Facturi](images/vz004_13_valoare_retur.png)

## 10. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din nota de credit.
- Verificați liniile împreună cu contabilul.

![Pagina Elemente jurnal a notei de credit](images/vz004_09_verificare_note_contabile.png)

## 11. Urmăriți retururile pe motive

Acest pas apare numai dacă firma folosește motivele de retur.

- În lista de comenzi, citiți coloana **Motiv retur**.

![Lista de comenzi, cu coloana Motiv retur](images/vz004_14_lista_motiv_retur.png)

- Pentru totaluri pe motive, deschideți **Vânzări → Raportare → Vânzări**.
- Treceți pe vizualizarea pivot și grupați rândurile după **Motiv retur** sau după **Data motiv retur**.

![Analiza vânzărilor, grupată după Motiv retur](images/vz004_15_analiza_motiv_retur.png)

Coloana **Total** arată valoarea comenzilor, nu valoarea returnată. Meniul **Raportare** este vizibil pentru administratorul de vânzări.

Pentru reclamații în garanție, cu cerere de retur și urmărirea rezolvării, vedeți articolul [Retururi și garanții (RMA)](retururi-si-garantii/01-retururi-si-garantii-rma.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Crează factura** nu apare după retur, iar produsul se facturează pe **Cantități comandate**. | Creați nota de credit din factură, cu butonul **Notă credit**. |
| Clientul primește alte bucăți în locul celor returnate. | Apăsați **Schimb** pe retur. Odoo creează o nouă livrare cu aceleași produse și cantități. |
| Factura este deja încasată. | Nota de credit rămâne ca sumă de restituit. Restituiți banii sau, cu acordul clientului, folosiți suma la factura următoare. În numerar puteți restitui cel mult 5.000 lei unei firme și 10.000 lei unei persoane fizice. |
| Butonul **Retur** nu apare pe livrare. | Validați întâi livrarea. Pe un retur, Odoo afișează **Schimb** în locul butonului **Retur**. |
| **Valoare retur** este 0 după confirmarea notei de credit. | Așteptați calculul zilnic. Verificați că există motivul și că nota de credit este în starea **Postat**. |
| **Valoare retur** nu se poate modifica. | Odoo o calculează singur. Pentru completare manuală, cereți administratorului să schimbe setarea. |
| Motivul nu apare în lista de pe comandă. | Motivul este dezactivat. Reactivați-l în **Cauze de retur**. |

**Proces:** VZ004
