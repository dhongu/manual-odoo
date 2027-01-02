# Rezolvarea și închiderea cererii

Stabiliți ce primește clientul, pregătiți documentele și închideți cererea.

## 1. Alegeți rezolvarea

Câmpul **Rezolvare** apare după aprobarea cererii, deci puteți hotărî și înainte de sosirea coletului.

- În **Rezolvare**, selectați una dintre opțiunile din tabel.

| Rezolvare | Ce documente pregătiți |
|---|---|
| **Trimitem alt produs** | **Comandă de înlocuire** și, dacă există taxă, **Factură taxă** |
| **Schimb pe o comandă nouă** | **Comandă de schimb** și notă de credit |
| **Reparăm și returnăm** | niciun document de bani |
| **Returnăm banii** | notă de credit; completați **IBAN pentru returnarea banilor** |
| **Banii rămân în contul clientului** | notă de credit, fără IBAN |
| **Cerere refuzată** | niciun document de bani |

Opțional, completați **Motiv de închidere**, pentru raportare.

Coloanele **Înlocuit cu** și **Observație** sunt ascunse la început. Le activați din selectorul de coloane al listei de produse.

## 2. Primiți marfa și faceți nota de credit

Butonul **Primește și creditează** încheie recepția și creditarea dintr-o singură apăsare. Butonul apare la **Returnăm banii**, **Banii rămân în contul clientului** și **Schimb pe o comandă nouă**. Îl poate folosi și un operator din depozit fără drepturi de facturare, dacă este utilizator în aplicația **Inventar**.

- Verificați că fiecare produs are verdict și cantitatea primită corectă.
- Apăsați **Primește și creditează**.

![Cererea primită, cu Returnăm banii în Rezolvare, IBAN-ul și butonul Primește și creditează](../images/rm_35_primeste_crediteaza.png)

Odoo validează transferurile de retur, apoi creează câte o notă de credit pentru fiecare factură a produselor. Dacă există taxă de manipulare, Odoo creează și o factură separată pentru taxă, în ciornă.

Responsabilul cererii primește câte o activitate pentru banii de returnat, pentru produsele care nu au fost în colet și pentru cele venite în plus. Odoo nu face plata către client.

:::{important}
Înainte de plată, verificați cu contabilul dacă factura inițială a fost încasată. Dacă nu, nota scade datoria clientului și returnați doar suma încasată în plus.
:::

- Deschideți notele cu butonul **Note de credit** și verificați totalul.

![Cererea după creditare, cu butoanele Note de credit și Transferuri și activitatea pentru banii de returnat](../images/rm_36_dupa_creditare.png)

![Nota de credit în ciornă](../images/rm_26_nota.png)

Totalul notelor este egal cu **Total** de pe cerere. Dacă setarea **Taxa de transport** o cere și s-a întors toată marfa facturată, notele cuprind și transportul, iar suma apare pe cerere la **Transport creditat**.

Notele minus factura de taxă dau suma din **De returnat clientului**. Linia de taxă apare și pe comanda inițială a clientului.

:::{important}
Dacă nota este în ciornă, contabilul o confirmă din **Contabilitate → Clienți → Note credit**. Abia atunci ea devine document contabil. Dacă nota intră în RO e-Factura, contabilul o transmite în cel mult 5 zile lucrătoare de la emitere. Termenul curge și pentru notele înregistrate automat.
:::

Nota păstrează cota TVA a facturii inițiale. La facturile în valută, nota păstrează și cursul facturii inițiale, chiar dacă modificați data notei.

- Un produs fără factură confirmată nu primește notă de credit. Ajustați comanda.
- Dacă produsul s-a vândut cu bon fiscal, cereți contabilului documentele de retur. Nu se emite bon fiscal negativ.
- La **Banii rămân în contul clientului**, suma se compensează cu o factură neîncasată sau cu factura următoare. Alegeți această rezolvare doar cu acordul clientului. Altfel, returnați banii.

### Când rămâne nota în ciornă

Dacă firma a bifat **Înregistrează notele de credit ale retururilor**, Odoo înregistrează singur nota în cazurile simple. Nota rămâne totuși în ciornă, iar motivul apare în istoricul cererii, de exemplu când:

- cererea este de garanție sau un produs creditat nu are verdictul bun;
- cererea are taxă de manipulare sau comanda are avans ori linie de discount;
- marfa nu a intrat toată în stoc sau au venit mai multe produse decât s-au cerut;
- vânzarea are deja o notă de credit făcută de mână;
- factura este din alt exercițiu financiar, perioada este închisă sau coletul a fost primit în altă lună.

Contabilul verifică aceste note și le confirmă.

### Faceți documentele pe rând

Dacă vreți să verificați fiecare document înainte de următorul, folosiți butoanele separate:

- Apăsați **Repune în stoc**, apoi validați transferul.
- Apăsați **Notă credit**. Odoo creează notele în ciornă și, dacă este cazul, factura de taxă.

![Cererea verificată, cu Returnăm banii în Rezolvare, IBAN-ul și butonul Notă credit](../images/rm_15_rezolvare.png)

## 3. Schimbați produsul pe o comandă nouă

La **Schimb pe o comandă nouă**, clientul primește alt produs la prețul lui. Schimbul are două documente: nota de credit pentru produsul întors și factura comenzii noi.

- Apăsați **Comandă de schimb**. Odoo creează o ofertă pentru același client, la prețurile obișnuite.

![Cererea aprobată, cu Schimb pe o comandă nouă în Rezolvare și butonul Comandă de schimb](../images/rm_37_schimb.png)

- Verificați produsele, cantitățile și prețurile din ofertă, apoi confirmați-o și facturați-o ca pe orice comandă.
- După sosirea și verificarea coletului, apăsați **Primește și creditează**.

Puteți crea comanda imediat după aprobare, înainte să vină coletul. Dacă noua comandă există deja, selectați-o în câmpul **Comandă de schimb** în loc să apăsați butonul.

Dacă factura inițială este neîncasată, nota înregistrată se compensează întâi cu ea. Suma rămasă apare pe factura nouă, la creditele nealocate, iar contabilul o alocă. Clientul plătește sau primește diferența.

Taxa de manipulare se facturează separat și la schimb.

## 4. Trimiteți produsul înlocuitor sau înapoi

- Pentru înlocuire, apăsați **Comandă de înlocuire**. Odoo creează o ofertă cu produsul la preț 0.

![Cererea verificată, cu butonul Comandă de înlocuire](../images/rm_27_inlocuire.png)

- Folosiți prețul 0 doar pentru același produs, dat în schimb în garanție.
- Pentru alt produs, chiar de aceeași valoare, alegeți rezolvarea **Schimb pe o comandă nouă**.
- Produsul înlocuitor pleacă cu aviz de însoțire, cu numărul cererii și cauza reală.
- La garanție, scrieți pe aviz „înlocuire în garanție, fără factură”.
- Stabiliți cu contabilul tratamentul TVA și celelalte documente.
- Coloana **Înlocuit cu** pune alt produs pe ofertă, tot cu preț 0. Folosiți-o numai cu acordul contabilului.
- Verificați cantitatea și unitatea din ofertă. Odoo păstrează unitatea liniei returnate, de exemplu duzina. Dacă produsul nou are o unitate incompatibilă, Odoo pune unitatea lui, cu aceeași cantitate.
- Dacă există taxă, apăsați **Factură taxă** înainte de **Rezolvat**.

Când verificarea nu găsește defectul, marfa rămâne a clientului. Țineți-o separat, nu o repuneți în stoc și restituiți-o cu aviz. Contabilul o urmărește în afara bilanțului.

Dacă marfa a intrat deja în stoc printr-un transfer de retur validat, apăsați **Trimite înapoi la client** și confirmați. Transferul de ieșire folosește curierul cererii.

![Cererea verificată, cu butonul Trimite înapoi la client](../images/rm_28_inapoi.png)

## 5. Închideți cererea

- Apăsați **Rezolvat**. Clientul primește e-mailul de rezolvare.

În portal, clientul vede toate etapele bifate, rezolvarea și textul din **Ce îi spunem clientului**.

![Pagina din portal a unei cereri rezolvate, cu rezolvarea Returnăm banii](../images/rm_08_rezolvat.png)

La o taxă de manipulare, portalul și fișa arată taxa și ce se întâmplă cu banii.

## 6. Urmăriți retururile

Deschideți **Retururi → Analiză**:

- **Retururi pe luni și tipuri**, pentru evoluția cererilor;
- **Produse returnate**, pentru cantitățile returnate, cu motivul și verdictul.

![Graficul retururilor pe luni, împărțit pe tipuri](../images/rm_19_analiza.png)

## Cazuri speciale

| Mesaj | Ce faceți |
|---|---|
| **Ca să dăm banii înapoi avem nevoie de IBAN-ul clientului** | completați IBAN-ul sau sunați clientul; dacă banii se întorc și pe altă cale, administratorul poate debifa **IBAN obligatoriu la rambursare** |
| **Alege ce facem** | completați **Rezolvare** |
| **Nu e nimic de creditat: niciun produs nu s-a întors în colet** | corectați cantitatea primită sau verdictul; dacă nu a venit nimic, nu faceți notă de credit |
| **Transferul … nu are cantitatea primită pe cerere** | corectați cantitatea de pe transfer; dacă greșeala este pe cerere, anulați transferul și corectați **Cantitate primită**, apoi apăsați din nou |
| **Transferul … nu s-a putut valida** | deschideți transferul, completați ce lipsește, de exemplu lotul, și validați-l |
| **Doar un utilizator de stoc poate primi marfa unui retur** | cereți dreptul de utilizator în aplicația **Inventar** |
| **… nu are nicio factură înregistrată** | ajustați comanda în loc de notă de credit |
| **Această cerere reține o taxă de manipulare** | setați produsul pentru taxă, apoi apăsați din nou butonul |
| **Taxa de manipulare se facturează pe comanda de vânzare** | împărțiți cererea pe comenzi sau confirmați comanda |

O cerere refuzată, anulată sau rezolvată se poate deschide din nou cu **Redeschide**. Butonul **Anulează** închide o cerere fără rezolvare.

**Proces:** VZ025
