# Retur produse stocabile

Un retur are loc când clientul trimite înapoi produse cumpărate, de exemplu pentru că sunt defecte. Primiți marfa în stoc și apoi corectați factura printr-o notă de credit.

Fluxul folosește aplicațiile **Vânzări**, **Inventar** și **Contabilitate**. Dacă firma urmărește motivele retururilor, notați și motivul pe comandă.

## Înainte de a începe

- Comanda este confirmată, livrarea este **Efectuat**, iar factura este **Postat**.
- Produsul din exemplu are **Politică de facturare** pe **Cantități livrate**.
- Motivele de retur apar numai dacă funcția este instalată în firma dumneavoastră.

În exemplu, clientul a primit 5 rafturi și returnează 2.

## 1. Deschideți livrarea

- Deschideți comanda de vânzare a clientului.
- Apăsați butonul **Livrare** din partea de sus.

![Comanda livrată și facturată, cu butonul Livrare încadrat](images/vz004_01_comanda.png)

## 2. Porniți returul

- Pe livrare, apăsați **Retur**.

![Livrarea în starea Efectuat, cu butonul Retur încadrat](images/vz004_02_retur.png)

Odoo deschide fereastra **Retur**, cu produsele livrate.

- În coloana **Cantitate**, introduceți cantitatea primită înapoi.
- Apăsați **Retur**.

![Fereastra Retur, cu cantitatea 2 și butonul Retur încadrate](images/vz004_03_asistent.png)

Celelalte butoane au alt efect:

- **Retur toate**: returnează tot ce s-a livrat.
- **Retur pentru schimb**: creează returul și o nouă livrare pentru aceleași produse.

Odoo creează o recepție de retur, legată de livrarea inițială.

## 3. Validați returul

- Verificați produsele și cantitățile primite.
- Apăsați **Validează**.

![Recepția de retur, cu cantitatea și butonul Validează încadrate](images/vz004_04_retur.png)

Returul trece în starea **Efectuat**. Odoo adaugă produsele în stoc și scade cantitatea din coloana **Livrat** a comenzii.

![Recepția de retur în starea Efectuat](images/vz004_05_validat.png)

Dacă marfa a fost vândută în anul anterior, anunțați contabilul înainte de confirmarea notei de credit.

Păstrați documentul de retur sau acordul scris cu clientul.

## 4. Alegeți motivul returului

Acest pas apare numai dacă firma folosește motivele de retur. Motivul nu creează documente și nu schimbă factura.

- Pe comanda de vânzare, deschideți pagina **Alte informații**.
- Selectați valoarea din **Motiv retur**. Apoi salvați.

![Pagina Alte informații, cu lista câmpului Motiv retur încadrată](images/vz004_06_motiv.png)

Odoo reține data primei alegeri. Lista motivelor este la **Vânzări → Configurare → Cauze de retur**, unde le puteți adăuga sau dezactiva.

![Lista Cauze de retur](images/vz004_13_cauze.png)

## 5. Creați nota de credit

- În comandă, apăsați **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.

![Fereastra de creare a facturii din comanda cu retur](images/vz004_07_fereastra.png)

Odoo calculează diferența dintre cantitatea livrată și cea facturată. Rezultatul este o **Notă credit client** în starea **Ciornă**.

![Nota de credit ciornă, cu linia de 2 bucăți și butonul Confirmă încadrate](images/vz004_08_ciorna.png)

**Varianta din factură.** Pe factura clientului, apăsați **Notă credit**, verificați **Data stornării**, apoi apăsați **Inversare**. La un retur parțial, modificați cantitățile în ciornă. Folosiți o singură variantă pentru același retur.

![Fereastra Notă credit deschisă din factură, cu butonul Inversare încadrat](images/vz004_11_din_factura.png)

## 6. Confirmați nota de credit

Nota de credit corectează factura și păstrează cota de TVA de pe factura inițială.

:::{warning}
Emiteți nota în luna returului. Recomandăm cel târziu 15 ale lunii următoare, deoarece apoi clientul plătitor de TVA emite autofactură.
:::

Transmiteți nota în e-Factura în cel mult 5 zile lucrătoare de la emitere.

- Verificați liniile, cantitățile și taxele.
- Apăsați **Confirmă**.

![Nota de credit în starea Postat, pentru 2 bucăți](images/vz004_09_nota_credit.png)

Dacă apare **Debit nealocat**, apăsați **Adaugă** lângă factura comenzii, ca să legați documentele.

## 7. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal** din nota de credit.

![Pagina Elemente jurnal a notei de credit, cu liniile notei încadrate](images/vz004_10_nota_contabila.png)

Nota de credit folosește conturile facturii, cu sume negative (în roșu):

| Cont | Debit | Credit |
|---|---|---|
| 411100 Clienți | -484,00 | |
| 707000 Venituri din vânzarea mărfurilor | | -400,00 |
| 442700 TVA colectată | | -84,00 |

Ieșirea și reintrarea mărfii în gestiune se înregistrează separat.

## 8. Urmăriți retururile

Acest pas apare numai dacă firma folosește motivele de retur.

Câmpul **Valoare retur** arată totalul notelor de credit, cu TVA. Odoo îl calculează o dată pe zi, nu la confirmare.

![Comanda cu Motiv retur, Valoare retur și butonul Facturi încadrate](images/vz004_12_comanda.png)

- În lista de comenzi, citiți coloana **Motiv retur**.
- Pentru totaluri pe motive, deschideți **Vânzări → Raportare → Vânzări** și grupați după **Motiv retur**.

Pentru reclamații în garanție, vedeți articolul [Retururi și garanții (RMA)](retururi-si-garantii/01-retururi-si-garantii-rma.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| **Crează factura** nu apare după retur, iar produsul se facturează pe **Cantități comandate**. | Creați nota de credit din factură, cu butonul **Notă credit**. |
| Factura este deja încasată. | Nota de credit rămâne de restituit. Restituiți banii sau, cu acordul clientului, folosiți suma la factura următoare. |
| Restituiți în numerar. | Cel mult 5.000 lei pentru o firmă și 10.000 lei pentru o persoană fizică, pe factura stornată. Restul se restituie prin bancă. |
| Butonul **Retur** nu apare. | Validați întâi livrarea. |
| **Valoare retur** este 0 după nota de credit. | Așteptați calculul zilnic. Verificați motivul și că nota este **Postat**. |
| Motivul nu apare în listă. | Motivul este dezactivat. Reactivați-l în **Cauze de retur**. |

**Proces:** VZ004
