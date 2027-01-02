# Gestionare comenzi de dezmembrare

Dezmembrarea desface un produs finit în componentele din lista de materiale. Produsul iese din stoc, iar componentele revin în stoc.

## Înainte de a începe

- Produsul are stoc și o listă de materiale (vedeți [Gestionare liste de materiale](gestionare-liste-de-materiale.md)).
- Categoriile au conturile corecte, ca în [Comenzi de producție](comenzi-de-productie.md).
- Meniul este disponibil fără o setare separată.

## 1. Creați comanda de dezmembrare

- Deschideți **Producție → Operații → Comenzi dezmembrare**.
- Apăsați **Nou(ă)**.

![Lista comenzilor de dezmembrare, cu butonul Nou(ă) încadrat](images/dez_01_lista.png)

## 2. Completați comanda

- Dacă produsul provine dintr-o comandă de producție, selectați **Comanda de Producție**. Odoo completează **Produs** și **Listă de materiale**.
- Altfel, selectați **Produs** și **Listă de materiale**.
- Verificați **Cantitate**. Cu o comandă sursă, Odoo propune toată cantitatea produsă, deci modificați-o dacă desfaceți mai puțin.

  :::{warning}
  **Dezmembrare** mișcă stocul și înregistrează notele contabile. Comanda efectuată nu se poate șterge.
  :::
- Apăsați **Dezmembrare**.

![Comanda de dezmembrare în ciornă, cu comanda sursă, produsul, cantitatea 1 și butonul Dezmembrare încadrate](images/dez_02_comanda.png)

## 3. Verificați mișcările

Comanda trece în starea **Efectuat**.

- Apăsați **Mișcări produs**.

![Comanda de dezmembrare efectuată, cu butonul Mișcări produs încadrat](images/dez_03_efectuata.png)

Componentele revin în stoc, iar produsul finit iese din stoc.

![Mișcările dezmembrării: componentele intră în stoc, masa iese](images/dez_04_miscari.png)

## Notele contabile

În exemplu, desfaceți o masă. Odoo o scoate la costul mediu din stoc, de 193,64 lei.

| Caz | Debit | Credit | Sumă |
|---|---|---|---|
| Cu comandă sursă: masa | 345 Produse finite | 711 Venituri aferente costurilor stocurilor de produse | -193,64 lei (în roșu) |
| Cu comandă sursă: blat, picioare și șuruburi | 601 Cheltuieli cu materiile prime | 301 Materii prime | -100,00, -60,00 și -10,00 lei (în roșu) |
| Fără comandă sursă: masa | 711 Venituri aferente costurilor stocurilor de produse | 345 Produse finite | 193,64 lei |
| Fără comandă sursă: blat, picioare și șuruburi | 301 Materii prime | 601 Cheltuieli cu materiile prime | 100,00, 60,00 și 10,00 lei |

În exemplu, componentele revin în stoc cu 170,00 lei. Diferența de 23,64 lei este costul operațiilor: nu revine în stoc și micșorează rezultatul lunii dezmembrării. Dacă prețurile componentelor s-au schimbat, diferența poate fi alta.

Dacă produsul a fost fabricat într-un an anterior, cereți acordul contabilului înainte de dezmembrare.

:::{warning}
Odoo readuce toate componentele ca fiind bune. Dacă unele sunt deteriorate sau lipsesc, anunțați contabilul și folosiți procesul-verbal de dezmembrare, dacă îl aveți instalat.
:::

## Când folosiți procesul-verbal de dezmembrare

Folosiți comanda de dezmembrare de mai sus când obțineți exact componentele din listă.

Folosiți **Inventar → Operații → Ajustări → Dezmembrări** dacă rezultatul diferă. Exemple: alte articole, pierderi sau o comisie cu motiv. Meniul apare numai dacă funcția este instalată.

- Selectați **Articol dezmembrat**.
- Dacă funcția pentru liste de materiale este instalată, apăsați **Încarcă din lista de materiale** și confirmați cu **Ok**.
- Modificați rândurile din **Rezultate** după ce ați obținut efectiv.

Documentul repartizează tot costul produsului, inclusiv operațiile, pe articolele rezultate. Numai pierderile marcate **Peste normă**, cu o valoare, micșorează rezultatul. Valoarea unei componente poate depăși costul ei de achiziție. Stabiliți cu contabilul metoda de repartizare înainte de prima utilizare.

![Proces-verbal de dezmembrare în ciornă, cu articolul, butonul Încarcă din lista de materiale și rândurile de rezultate încadrate](images/dez_05_liber.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare **Cantitate insuficientă pentru dezmembrare**. | Verificați stocul produsului în locația sursă. |
| Produsul sau componentele au lot ori serie. | Completați lotul. Pentru componente urmărite, selectați și comanda sursă. |

**Proces:** PD008
