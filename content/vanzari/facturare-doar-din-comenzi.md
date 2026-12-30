# Facturarea produselor stocabile din comenzi

În Odoo, cantitatea din stoc scade la livrare și crește la recepție, nu la factură. O factură cu marfă, emisă fără comandă, nu este legată de nicio mișcare de stoc.

Puteți cere ca marfa să fie facturată doar din comenzi. Atunci Odoo nu confirmă o factură cu marfă care nu vine dintr-o comandă. Articolul este pentru cei care emit și înregistrează facturi și pentru administrator.

Fluxul rămâne: comandă, livrare sau recepție, factură.

## Înainte de a începe

Controlul privește doar produsele de tip **Bunuri** cu opțiunea **Urmărește stocul** bifată. Serviciile și celelalte bunuri nu sunt verificate.

- Hotărâți ce facturi trec prin comenzi: cele de client, cele de furnizor sau ambele.
- Pe produsele vândute, setați **Politică de facturare** pe **Cantități livrate**, în pagina **Informații generale**.
- Pe produsele cumpărate, setați **Politică control** pe **Pe cantitățile primite**, în pagina **Achiziții**. Câmpul este vizibil pentru administratorul de achiziții.

Fără aceste două setări, puteți confirma factura din comandă înainte de livrare sau de recepție.

Opțiunile de mai jos le activează un administrator. Ele se salvează separat pentru fiecare companie. Dacă lucrați cu mai multe companii, alegeți întâi compania.

## 1. Activați controlul pentru facturile de client

- Deschideți aplicația **Contabilitate** (sau **Facturare**), apoi **Configurare → Setări**.
- În secțiunea **Facturi clienți**, bifați **Facturi clienți pentru produse stocabile doar din comenzi de vânzare**.
- Apăsați **Salvează**.

![Setările de facturare, cu opțiunea pentru facturile de client bifată](images/fdc_01_setare_facturi_clienti.png)

## 2. Activați controlul pentru facturile de furnizor

Activați această opțiune doar dacă toate cumpărările de marfă trec prin comenzi de achiziție.

- În aceeași pagină, în secțiunea **Facturi furnizor**, bifați **Facturi furnizori pentru produse stocabile doar din comenzi de achiziție**.
- Apăsați **Salvează**.

![Setările de facturare, cu opțiunea pentru facturile de furnizor bifată](images/fdc_02_setare_facturi_furnizori.png)

## 3. Vindeți marfa prin comandă

- Creați comanda în aplicația **Vânzări** și apăsați **Confirmă**.
- Deschideți livrarea din comandă și validați-o.
- Reveniți în comandă și apăsați **Crează factura**.
- Confirmați factura cu **Confirmă**.

Factura se confirmă, deoarece liniile ei vin din comandă. Pașii în detaliu sunt în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## 4. Cumpărați marfa prin comandă

- Creați comanda în aplicația **Achiziții** și apăsați **Confirmă comanda**.
- Deschideți recepția din comandă și validați-o.
- Reveniți în comandă și apăsați **Creați facturi**.
- Completați data facturii și apăsați **Confirmă**.

Dacă ați început direct factura de furnizor, alegeți comanda în câmpul **Completare automată**.

## 5. Ce se întâmplă cu o factură fără comandă

Creați o factură în **Clienți → Facturi**, fără comandă, cu un produs stocabil. La apăsarea butonului **Confirmă**, apare fereastra **Operație invalidă**. Mesajul enumeră produsele fără comandă, iar factura rămâne în ciornă.

![Factură de client fără comandă de vânzare, oprită cu mesajul Operație invalidă](images/fdc_03_factura_client_fara_comanda.png)

În **Furnizori → Facturi**, factura fără comandă de achiziție este oprită la fel.

![Factură de furnizor fără comandă de achiziție, oprită cu mesajul Operație invalidă](images/fdc_04_factura_furnizor_fara_comanda.png)

Pentru a continua, creați comanda, livrați sau recepționați marfa și facturați din comandă. Dacă linia a fost adăugată din greșeală, ștergeți-o.

## Cazuri speciale

| Situație | Ce se întâmplă și ce faceți |
|---|---|
| Mesajul „produsele stocabile se pot factura doar dintr-o comandă de vânzare” | Factura, nota de credit sau bonul are o linie cu marfă fără comandă de vânzare. Facturați din comandă. |
| Mesajul „produsele stocabile se pot factura doar dintr-o comandă de achiziție” | Factura, rambursarea sau bonul de furnizor are o linie fără comandă de achiziție. Completați din comandă. |
| Adăugați manual o linie cu marfă pe o factură din comandă | Linia nouă oprește confirmarea. Adăugați produsul în comandă sau ștergeți linia. |
| Duplicați o factură făcută din comandă | Copia nu păstrează legătura cu comanda și nu se confirmă. |
| Stornați o factură făcută din comandă | Folosiți butonul **Notă credit** de pe factură. Legătura cu comanda se păstrează. |
| Stornați o factură veche, emisă fără comandă | Nota de credit este oprită. Cereți administratorului să debifeze temporar opțiunea, apoi să o bifeze la loc. |
| Confirmați din listă, cu **Acțiuni → Confirmă înregistrările** | Controlul se aplică la fel. |
| Factura are **Postare automată** | La data programată, factura oprită rămâne în ciornă. Motivul apare în istoricul ei, iar **Postare automată** trece pe **Nu**. |
| Factura vine din punctul de vânzare | Nu este verificată, deoarece marfa iese prin casa de marcat. |
| Decont de cheltuieli cu un produs | Pentru cheltuieli, folosiți un serviciu sau un bun fără **Urmărește stocul**. Altfel, după aprobare, chitanța de achiziție a decontului nu se confirmă. Marfa cumpărată pentru stoc se înregistrează prin comandă de achiziție și recepție. |
| Opțiunea este bifată, dar factura trece | Verificați compania facturii și opțiunea **Urmărește stocul** de pe produs. |
| Folosiți și [Vânzare directă cu livrare din factură](livrare-din-factura.md) | Nu folosiți cele două împreună: controlul oprește factura fără comandă înainte de livrare. |
