# Rezolvarea și închiderea cererii

După verificare, stabiliți ce primește clientul, pregătiți documentele și închideți cererea.

## 1. Alegeți rezolvarea

- În **Rezolvare**, selectați una dintre opțiunile din tabel.

| Rezolvare | Ce documente pregătiți |
|---|---|
| **Trimitem alt produs** | **Comandă de înlocuire** și, dacă există taxă, **Factură taxă** |
| **Reparăm și returnăm** | niciun document de bani |
| **Returnăm banii** | **Notă credit**; completați **IBAN pentru returnarea banilor** |
| **Banii rămân în contul clientului** | **Notă credit**, fără IBAN |
| **Cerere refuzată** | niciun document de bani |

![Cererea verificată, cu Returnăm banii în Rezolvare, IBAN-ul și butonul Notă credit](../images/rm_15_rezolvare.png)

Opțional, completați **Motiv de închidere**, pentru raportare.

Coloanele **Înlocuit cu** și **Observație** sunt ascunse la început. Le activați din selectorul de coloane al listei de produse.

## 2. Pregătiți nota de credit

- Apăsați **Notă credit**. Odoo creează nota în ciornă, legată de factura clientului.
- Deschideți-o cu butonul **Notă de credit** și verificați totalul.

![Nota de credit în ciornă](../images/rm_26_nota.png)

Totalul notei este egal cu **Total** de pe cerere. Dacă există taxă de manipulare, Odoo face și o factură separată pentru taxă, tot în ciornă.

Nota minus factura de taxă dă suma din **De returnat clientului**. Linia de taxă apare și pe comanda inițială a clientului.

**Atenție:** contabilul confirmă nota din **Contabilitate → Clienți → Note credit**. Abia atunci ea devine document contabil. Contabilul o transmite apoi în e-Factura, în cel mult 5 zile lucrătoare de la emitere.

La facturile în valută, nota păstrează cursul facturii inițiale. Dacă modificați data facturii în ciornă, contabilul verifică din nou cursul.

- Un produs fără factură confirmată nu primește notă de credit. Ajustați comanda.
- Dacă produsul s-a vândut cu bon fiscal, cereți contabilului factura de retur.
- Dacă produsele au fost facturate pe mai multe facturi, contabilul leagă nota de factura potrivită.
- La **Banii rămân în contul clientului**, suma se compensează cu o factură neîncasată sau cu factura următoare. Alegeți această rezolvare doar cu acordul clientului. Altfel, returnați banii.

## 3. Trimiteți produsul înlocuitor sau înapoi

- Pentru înlocuire, apăsați **Comandă de înlocuire**. Odoo creează o ofertă cu produsul la preț 0.

![Cererea verificată, cu butonul Comandă de înlocuire](../images/rm_27_inlocuire.png)

- Folosiți prețul 0 doar pentru același produs sau pentru unul de aceeași valoare.
- Dacă valoarea diferă, faceți notă de credit pentru produsul returnat și o comandă nouă, la prețul ei.
- Produsul înlocuitor pleacă cu aviz de însoțire. Scrieți pe aviz că este o înlocuire în garanție și numărul cererii.
- Stabiliți cu contabilul tratamentul TVA și celelalte documente.
- Pentru alt produs în loc, completați coloana **Înlocuit cu** înainte de a apăsa butonul.
- Verificați cantitatea și unitatea din ofertă. Odoo păstrează unitatea liniei returnate, de exemplu duzina. Dacă produsul nou are o unitate incompatibilă, Odoo pune unitatea lui, cu aceeași cantitate.
- Dacă există taxă, apăsați **Factură taxă** înainte de **Rezolvat**.

Când verificarea nu găsește defectul, returnați marfa clientului:

- Validați întâi transferul de retur.
- Apăsați **Trimite înapoi la client** și confirmați. Transferul de ieșire folosește curierul cererii.

![Cererea verificată, cu butonul Trimite înapoi la client](../images/rm_28_inapoi.png)

## 4. Închideți cererea

- Apăsați **Rezolvat**. Clientul primește e-mailul de rezolvare.

În portal, clientul vede toate etapele bifate, rezolvarea și textul din **Ce îi spunem clientului**.

![Pagina din portal a unei cereri rezolvate, cu rezolvarea Returnăm banii](../images/rm_08_rezolvat.png)

La o taxă de manipulare, portalul și fișa arată taxa și ce se întâmplă cu banii.

## 5. Urmăriți retururile

Deschideți **Retururi → Analiză**:

- **Retururi pe luni și tipuri**, pentru evoluția cererilor;
- **Produse returnate**, pentru cantitățile returnate, cu motivul și verdictul.

![Graficul retururilor pe luni, împărțit pe tipuri](../images/rm_19_analiza.png)

## Cazuri speciale

| Mesaj | Ce faceți |
|---|---|
| **Ca să dăm banii înapoi avem nevoie de IBAN-ul clientului** | completați IBAN-ul sau sunați clientul |
| **Alege ce facem** | completați **Rezolvare** |
| **… nu are nicio factură înregistrată** | ajustați comanda în loc de notă de credit |
| **Această cerere reține o taxă de manipulare** | setați produsul pentru taxă, apoi apăsați din nou **Notă credit** |
| **Taxa de manipulare se facturează pe comanda de vânzare** | împărțiți cererea pe comenzi sau confirmați comanda |

O cerere refuzată, anulată sau rezolvată se poate deschide din nou cu **Redeschide**. Butonul **Anulează** închide o cerere fără rezolvare.
