# Recepția coletului și verificarea produselor

Depozitul primește coletul, dă un verdict pe fiecare produs și repune în stoc marfa bună.

## 1. Recepționați coletul

- Deschideți **Retururi → Retururi → Recepție colet (scanare)**.
- Scanați codul de bare de pe fișă sau AWB-ul. Cererea se deschide singură, în starea **Primit**.
- Dacă nu puteți scana, apăsați **DESCHIDE** pe coletul din listă.

![Fereastra de recepție, cu câmpul de scanare și lista coletelor așteptate](../images/rma_13_receptie_scanare.png)

Spațiile, cratimele și literele mari sau mici din cod nu contează.

:::{important}
Nu scanați din nou o cerere **Verificată**. Scanarea o readuce la **Primit** și rescrie data primirii. Scanați numai cereri pe care le-ați aprobat.
:::

| Situație | Ce se întâmplă |
|---|---|
| Același cod se potrivește la mai multe cereri | Odoo afișează lista; alegeți cererea coletului din mână |
| Un colet cu cererea **Primit** este scanat a doua oară | cererea nu își schimbă starea; rămâne o notă în istoric |
| Cererea este închisă | Odoo o găsește și spune că returul este deja închis; deschideți cererea din registru și apăsați **Redeschide** |
| Odoo nu găsește nicio cerere | căutați clientul în registrul de retururi |

## 2. Dați verdictul

- Verificați **Cantitate primită**. Odoo o completează cu cantitatea cerută. Dacă au venit mai puține bucăți, corectați-o, iar **Cantitate lipsă** arată diferența.
- Selectați pe fiecare linie **Verdict**: **Bun, se repune în stoc**, **Defect confirmat**, **Nu are defectul reclamat**, **Deteriorat de client sau la transport** sau **Nu a ajuns în colet**.
- Apăsați **Verificat**. Dacă toate produsele sunt bune, apăsați **Toate sunt bune**. Butonul înlocuiește și verdictele deja alese cu **Bun**.

![Cererea primită, cu butonul Toate sunt bune și coloana Verdict](../images/rma_14_verificare_verdicte.png)

Suma de returnat și nota de credit urmează cantitatea primită, nu pe cea cerută. Un produs cu verdictul **Nu a ajuns în colet** nu se creditează.

Fără verdict pe fiecare produs, Odoo nu trece mai departe și afișează **Pune verdictul pe fiecare produs**.

## 3. Repuneți marfa în stoc

Dacă înapoiați banii, îi păstrați în contul clientului sau faceți un schimb pe o comandă nouă, puteți trece direct la [rezolvarea cererii](05-rezolvarea-si-inchiderea.md). Acolo, butonul **Primește și creditează** face și transferul de retur. În celelalte cazuri, urmați pașii de mai jos.

Alegeți **Rezolvare** înainte de **Repune în stoc** dacă există produse defecte și o locație pentru marfa defectă.

- Apăsați **Repune în stoc**. Odoo creează transferul de retur, legat de livrarea inițială.
- Deschideți transferul cu butonul **Transferuri**.
- Numărați marfa și apăsați **Validează**.

![Transferul de retur pregătit, cu butonul Validează și documentul sursă](../images/rma_16_transfer_retur.png)

:::{important}
Marfa intră în stoc abia după validarea transferului.
:::

Butonul **Repune în stoc** rămâne vizibil cât timp există cantitate primită care nu este pe un transfer. Acest lucru se întâmplă după un transfer anulat sau o cantitate corectată în sus. O nouă apăsare preia doar diferența.

Produsele cu verdictul **Defect confirmat** sau **Deteriorat de client sau la transport** intră printr-un transfer separat, în locația pentru marfa defectă. Acest lucru are loc doar dacă locația este setată.

![Transferul separat, spre locația Marfă defectă](../images/rma_25_transfer_marfa_defecta.png)

La **Reparăm și returnăm** sau **Cerere refuzată**, marfa defectă rămâne a clientului și nu intră în stoc. Țineți-o separat de marfa firmei și anunțați contabilul, care o urmărește până la restituire. După ce marfa defectă a intrat în stoc, cererea nu mai poate trece pe aceste două rezolvări.

Dacă locația nu este setată și există și produse bune, Odoo lasă o notă pe cerere. Cu numai produse defecte, apare **Nimic de repus în stoc**. În ambele cazuri, anunțați contabilul.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| **Nimic de repus în stoc** | verificați verdictele și dacă livrarea inițială este validată |
| Returul are nevoie de intervenție manuală | o parte din cantitate nu are livrare validată; rezolvați activitatea programată |
| Ați anulat transferul de retur | apăsați din nou **Repune în stoc**; transferul nou se leagă de cerere |

Următorul articol: [Rezolvarea și închiderea cererii](05-rezolvarea-si-inchiderea.md).

**Proces:** VZ025
