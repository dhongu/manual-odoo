# Reparații pentru clienți

Comanda de reparație urmărește un produs adus de client, de la primire până la predare. Ea consumă piesele din stoc și poate crea oferta pentru client.

Exemplul folosește o mașină de găurit vândută anterior, care revine în garanție cu un comutator defect.

## Înainte de a începe

- Aplicația **Reparații** este instalată.
- În **Inventar → Configurare → Setări** este activată opțiunea **Consignație**, ca să puteți păstra produsul pe numele clientului.
- Piesele de schimb sunt produse stocabile și au stoc.
- Ați verificat în factura sau în bonul inițial dacă produsul mai este în garanție.

## 1. Primiți produsul de la client

Produsul adus la reparat rămâne proprietatea clientului, de aceea îl primiți pe numele lui, separat de marfa dumneavoastră.

- Deschideți comanda de vânzare inițială și apăsați **Livrare**, pentru a găsi transferul cu care a plecat produsul.
- Pe livrarea efectuată, apăsați **Retur**.
- Completați cantitatea adusă ① și apăsați **Retur** ②.

![Fereastra Retur, cu cantitatea și cu butonul Retur](images/rep_01_retur.png)

- Pe recepția creată, selectați clientul în **Alocare proprietar** ①.
- Apăsați **Validează** ②.

![Recepția produsului adus la reparat, cu proprietarul completat](images/rep_02_receptie.png)

:::{warning}
Completați **Alocare proprietar** înainte de validare. Fără proprietar, Odoo tratează recepția ca pe un retur de marfă, stornează costul vânzării și trece produsul clientului în stocul firmei.
:::

Până la predare, comanda de vânzare arată o cantitate livrată mai mică. Nu creați o notă de credit, deoarece produsul se întoarce la client.

Dați clientului un document de primire cu starea, valoarea și accesoriile produsului. Trimiteți o copie contabilului, pentru evidența bunurilor primite la reparat.

## 2. Creați comanda de reparație

- Deschideți **Reparații → Comenzi** și apăsați **Nou(ă)**.
- Selectați clientul și **Produsul care va fi reparat** ①.
- În **Transfer** ②, selectați recepția de la pasul 1, ca documentele să rămână legate.
- Bifați **Sub garanție** ③ numai dacă produsul este în garanția dată de firma dumneavoastră, iar pentru alte reparații gratuite întrebați contabilul.
- În fila **Părți**, adăugați piesele de care aveți nevoie pentru reparație ④.

![Comanda de reparație, cu produsul, recepția, garanția și piesele](images/rep_03_comanda.png)

Coloana **Tip** arată ce se întâmplă cu fiecare piesă:

- **Adaugă**: piesa iese din stoc și se montează pe produs.
- **Elimină**: piesa demontată nu se mai folosește. Dacă această linie oprește încheierea reparației, vedeți „Cazuri speciale”.
- **Reciclare**: piesa demontată intră în stocul firmei și se poate folosi din nou.

:::{warning}
La **Reciclare**, piesa veche intră în stoc la costul uneia noi. Folosiți opțiunea numai cu acordul clientului și după ce stabiliți valoarea cu contabilul.
:::

Descrieți defectul reclamat în fila **Note Reparare**, ca tehnicianul să știe ce verifică.

## 3. Reparați produsul

- Apăsați **Confirmă reparația**, iar Odoo rezervă piesele și arată dacă sunt disponibile.
- Când începeți lucrul, apăsați **Începe Reparația**, astfel încât colegii să vadă stadiul.
- Dacă ați folosit mai multe sau mai puține piese, corectați cantitatea pe linie.
- După ce verificați că produsul funcționează, apăsați **Încheie reparația**.

![Comanda aflată în reparație, cu butonul Încheie reparația](images/rep_05_in_lucru.png)

La încheiere, piesele montate ies din stoc, iar costul lor trece pe cheltuieli. Înainte de prima reparație, stabiliți cu contabilul contul folosit pentru piese.

## 4. Facturați reparația în afara garanției

Dacă reparația se plătește, cereți acordul clientului înainte de a începe lucrul.

- Pe comanda de reparație fără bifa **Sub garanție**, apăsați **Creează Ofertă**.
- Odoo pune pe ofertă numai piesele adăugate, deci adăugați dumneavoastră manopera, ca serviciu.
- Trimiteți oferta, iar după acordul clientului apăsați **Confirmă**.
- După încheierea reparației, creați factura din comanda de vânzare, cel târziu în ziua de 15 a lunii următoare. Pentru un avans încasat, întrebați contabilul.

![Oferta creată din comanda de reparație, cu piesa și cu prețul ei](images/rep_08_oferta.png)

La o reparație în garanție nu este nevoie de ofertă, deoarece piesele au prețul zero.

## 5. Predați produsul clientului

- Deschideți recepția de la pasul 1 și apăsați **Retur**.
- Completați cantitatea care pleacă la client și apăsați din nou **Retur**.
- Verificați produsul pe livrarea creată, apoi apăsați **Validează** ①.

![Livrarea prin care produsul reparat se întoarce la client](images/rep_07_inapoi.png)

Odoo scoate produsul din stocul păstrat pe numele clientului, fără să înregistreze o nouă vânzare. Cereți clientului o semnătură de primire. Dacă transportați dumneavoastră produsul, întocmiți un aviz de însoțire în care scrieți că produsul reparat se întoarce la client.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Produsul nu a fost cumpărat de la dumneavoastră. | Creați o recepție nouă în **Inventar**, cu clientul în **Primit de la** și în **Alocare proprietar**. |
| Recepția a fost validată fără proprietar. | Nu începeți reparația, ci returnați produsul din recepție și repetați pasul 1. Anunțați contabilul, ca să verifice notele de stoc. |
| „Tipul de mișcare stoc românesc nu este setat pe mișcarea de stoc…” | Reparația are o linie cu tipul **Elimină**. Ștergeți linia și notați piesa demontată în **Note Reparare**, apoi încheiați reparația. |
| Piesa necesară nu este în stoc. | Confirmați comanda și aprovizionați piesa, iar starea componentelor se schimbă după recepție. |
| Produsul nu se poate repara. | Apăsați **Anulează reparația** și predați produsul ca la pasul 5. Pentru înlocuire sau rambursare, vedeți [Retururi și garanții](../vanzari/retururi-si-garantii-rma.md). |
| Clientul renunță după ce ați confirmat comanda. | Apăsați **Anulează reparația**, ca piesele rezervate să fie din nou disponibile. |
| Produsul are număr de serie. | Selectați seria pe recepție și pe comanda de reparație, ca istoricul ei să fie complet. |

## Articole conexe

- [Evidența echipamentelor](echipamente.md)
- [Retururi și garanții](../vanzari/retururi-si-garantii-rma.md)
- [Retur produse stocabile](../vanzari/retur-produse-stocabile.md)

**Proces:** RP001
