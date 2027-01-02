# Vânzare directă cu livrare din factură

Acest articol descrie vânzarea în care clientul primește marfa odată cu factura, de exemplu la ghișeu sau în magazin. Emiteți direct factura. La confirmare, Odoo creează comanda de vânzare, o confirmă și livrează produsele din stoc.

Folosiți acest flux numai când marfa pleacă la data facturii. Marfa predată mai devreme se înregistrează la data livrării și se facturează din livrare. Pentru vânzarea cu ofertă și livrare separată, vedeți [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Înainte de a începe

Configurarea se face o singură dată.

- Deschideți **Facturare → Configurare → Contabilitate → Jurnale**. În unele baze, aplicația se numește **Contabilitate**.
- Deschideți jurnalul de vânzări folosit pentru aceste facturi.
- În pagina **Note contabile**, bifați **Livrare din factură**. Opțiunea apare numai la jurnalele de tip **Vânzări**.

![Jurnalul de vânzări Facturi magazin, cu opțiunea Livrare din factură bifată](images/ldf_01_jurnal_livrare_din_factura.png)

Folosiți un jurnal separat, de exemplu **Facturi magazin**. Astfel, facturile din comenzi rămân pe fluxul obișnuit.

Verificați și următoarele:

- Depozitul are la **Livrare** opțiunea **Livrare (1 pas)**.
- Produsele au tipul **Bunuri**, opțiunea **Urmărește stocul** bifată și stoc disponibil.
- Utilizatorul care confirmă factura are drepturi de **Facturare** și de **Vânzări**. Drepturi separate de inventar nu sunt necesare.
- Cu dreptul **Utilizator: Numai documente proprii**, utilizatorul trebuie să fie **Agent de vânzări** pe factură. Pentru facturile altui agent, dați-i **Utilizator: Toate documentele**.

## 1. Creați factura

- Deschideți **Facturare → Clienți → Facturi** și apăsați **Nou(ă)**.
- Selectați jurnalul cu opțiunea activă și clientul.
- Adăugați produsele, cu cantitatea, prețul, reducerea și taxele.

Factura rămâne în starea **Ciornă**. Stocul nu se modifică încă.

![Factura de client în ciornă, cu butonul Confirmă evidențiat](images/ldf_02_factura_ciorna.png)

## 2. Confirmați factura

- Apăsați **Confirmă**.

Factura trece în starea **Postat**. În istoricul facturii apare mesajul că s-a generat comanda de vânzare, cu legătura către ea.

Odoo face automat următoarele:

- creează o comandă de vânzare numai cu produsele stocabile de pe factură;
- confirmă comanda;
- validează livrarea din stoc.

Costul mărfii se înregistrează contabil doar la produsele cu evaluare automată a stocului. La celelalte, descărcarea o face contabilul.

Serviciile, de exemplu transportul, rămân numai pe factură. Liniile preluate deja dintr-o comandă de vânzare nu se livrează a doua oară.

![Factura postată, cu butonul Comenzi de vânzare și mesajul din istoric](images/ldf_03_factura_confirmata.png)

## 3. Verificați comanda generată

- Pe factură, apăsați butonul **Comenzi de vânzare**.

Comanda este în starea **Comandă de vânzare**. Liniile apar livrate și facturate, cu cantitățile, prețurile, reducerile și taxele din factură.

![Comanda de vânzare generată, cu liniile livrate și facturate](images/ldf_04_comanda_generata.png)

## 4. Verificați livrarea

- Pe comandă, apăsați butonul **Livrare**.

Livrarea este în starea **Efectuat**. Coloana **Cantitate** este egală cu coloana **Necesar**.

![Livrarea validată, în starea Efectuat](images/ldf_05_livrare_validata.png)

## Retur pe aceeași factură

Dacă un client aduce înapoi marfă dintr-o vânzare anterioară și cumpără altceva, puteți pune returul pe factura nouă. Dacă returul depășește vânzarea, emiteți o notă de credit.

:::{important}
Marfa returnată așa intră în stoc la costul curent, nu la costul livrării inițiale. Pentru costul exact, faceți returul din livrarea inițială și emiteți o notă de credit.
:::

- Adăugați produsul returnat cu cantitate negativă.
- Scrieți în descrierea liniei numărul și data facturii inițiale.
- Folosiți prețul și taxele de pe factura inițială.
- Apăsați **Confirmă**.

![Factură în ciornă cu o linie de retur, cu valoare negativă](images/ldf_07_linie_cu_retur.png)

Odoo validează livrarea produselor vândute și un retur în stoc pentru cantitatea negativă. Pe comandă, butonul **Livrare** arată ambele transferuri.

![Comanda generată pentru factura cu retur, cu două transferuri](images/ldf_08_comanda_cu_retur.png)

## Cazuri speciale

| Situație | Ce faceți sau ce se întâmplă |
|---|---|
| Stocul nu ajunge. | Factura rămâne în ciornă. Alimentați stocul sau reduceți cantitatea, apoi confirmați din nou. |
| Mesajul „Livrarea din factură funcționează doar cu depozite care livrează într-un singur pas” | La depozit, alegeți **Livrare (1 pas)** sau folosiți fluxul obișnuit cu comandă. |
| Lotul sau numărul de serie nu se poate rezerva. | Verificați că există în stoc un lot sau un număr de serie disponibil. |
| Apare o eroare de acces la comanda de vânzare. | Verificați **Agent de vânzări** pe factură. Cereți administratorului drepturile de vânzări. |
| Confirmați mai multe facturi din listă. | Odoo livrează fiecare factură, ca la confirmarea din formular. |
| Factura este programată pentru o dată viitoare. | Odoo livrează când factura este postată. |
| Apăsați **Confirmă** pe o factură cu dată viitoare. | Nu confirmați. Factura s-ar posta imediat, iar marfa ar ieși din stoc înainte de data facturii. Așteptați data sau corectați-o. |
| Trebuie să corectați o factură postată. | Emiteți o notă de credit. Faceți și returul din livrare doar dacă marfa se întoarce. |
| Readuceți factura în ciornă. | Comanda și livrarea rămân. La o nouă confirmare, livrarea nu se reface. |
| Emiteți o notă de credit. | Nota de credit nu readuce marfa în stoc. |
| Factura vine din Punctul de vânzare. | Acest flux nu se aplică. |
| Moneda facturii nu are listă de prețuri. | Comanda este în moneda companiei, cu prețurile convertite la cursul din data facturii. |

Stocul insuficient afișează mesajul de mai jos, cu cantitatea disponibilă și cea cerută.

![Mesajul Operație invalidă pentru stoc insuficient](images/ldf_10_stoc_insuficient.png)

Nu folosiți acest flux împreună cu verificarea din articolul [Facturarea produselor stocabile din comenzi](facturare-doar-din-comenzi.md), deoarece verificarea refuză factura directă.
