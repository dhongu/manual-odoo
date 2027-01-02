# Execuție lucrare în teren

Tehnicianul înregistrează pe sarcină timpul, produsele, fișa de lucru și semnătura clientului.

## Înainte de a începe

- Sarcina are client, tehnician și dată planificată.
- Tehnicianul are depozit implicit (vedeți [Gestionare produse tehnicieni](gestionare-produse-tehnicieni.md)).

## 1. Deschideți sarcina

- Deschideți **Munca de teren → Sarcinile mele → Sarcini**.
- Apăsați pe sarcină. Implicit vedeți sarcinile dumneavoastră de azi și viitoare.

![Lista Sarcinile mele, cu sarcina de astăzi încadrată](images/tex_01_sarcinile_mele.png)

## 2. Porniți cronometrul

- Apăsați **Pornește**, când plecați de la depozit sau când ajungeți la client, după regula firmei.

![Sarcina de teren, cu butonul Pornește încadrat](images/tex_02_porneste.png)

## 3. Adăugați produsele folosite

- Apăsați **Produse** și adăugați materialele (vedeți [Gestionare produse tehnicieni](gestionare-produse-tehnicieni.md)).

## 4. Completați fișa de lucru

- Apăsați **Foaie de lucru**.
- La prima folosire a unui șablon, Odoo poate propune un exemplu. Alegeți **Începe de la zero**, dacă nu îl doriți.

![Sarcina în lucru, cu butonul Foaie de lucru încadrat](images/tex_03_foaie_de_lucru.png)

- Completați câmpurile și salvați.

![Fișa de lucru completată, cu câmpul și butonul de salvare încadrate](images/tex_04_fisa_de_lucru.png)

## 5. Opriți cronometrul

- Apăsați **Oprește**.

![Sarcina în lucru, cu butonul Oprește încadrat](images/tex_05_opreste.png)

- Verificați **Timp consumat** și corectați-l, dacă este cazul.
- Descrieți activitatea. Descrierea apare pe raportul clientului.
- Apăsați **Înregistrează timp**.

![Fereastra de timp, cu durata, descrierea și butonul Înregistrează timp încadrate](images/tex_06_inregistreaza_timp.png)

La intervale scurte, Odoo propune minimum 15 minute. Cu mai mulți tehnicieni, fiecare își înregistrează propriul timp.

## 6. Semnați raportul cu clientul

- Apăsați **Semnează raportul** pe sarcină. Se deschide raportul clientului.

![Sarcina, cu butonul Semnează raportul încadrat](images/tex_07_semneaza_raportul.png)

- Verificați raportul și apăsați **Semnează raportul**.

![Raportul clientului, cu butonul Semnează raportul încadrat](images/tex_08_raport_client.png)

- Verificați numele. Clientul alege **Desenați** sau **Încarcă**, apoi apasă **Semnează raportul**.

![Fereastra de semnătură, cu semnătura și butonul de semnare încadrate](images/tex_09_semnatura.png)

- Apăsați **Înapoi la modul de editare**.

## 7. Trimiteți raportul (opțional)

:::{warning}
**Trimite** expediază e-mailul către client și nu se poate retrage. Verificați adresa.
:::

- Apăsați **Trimite raport**.

![Sarcina, cu butonul Trimite raport încadrat](images/tex_10_trimite_raport.png)

- Verificați destinatarul, textul și fișierul atașat, apoi apăsați **Trimite**.

![Fereastra de e-mail cu raportul atașat și butonul Trimite încadrat](images/tex_11_email_raport.png)

## 8. Finalizați sarcina

:::{warning}
**Marchează ca efectuat** validează livrarea produselor și generează nota contabilă. Verificați cantitățile înainte.
:::

- Apăsați **Marchează ca efectuat**.

![Sarcina, cu butonul Marchează ca efectuat încadrat](images/tex_12_marcheaza_efectuat.png)

Orele și produsele apar livrate pe comanda de vânzare.

## 9. Facturați

Factura o creează utilizatorii cu drept de facturare. Deschideți comanda din butonul **Comandă de vânzare** de pe sarcină.

- Verificați coloana **Livrat**, apoi apăsați **Crează factura**.

![Comanda cu coloana Livrat și butonul Crează factura încadrate](images/tex_13_comanda_facturare.png)

- Apăsați **Creează ciornă**. Verificați liniile și conturile, apoi apăsați **Confirmă**. **Confirmă** postează factura.

![Factura în ciornă, cu butonul Confirmă încadrat](images/tex_14_factura_ciorna.png)

| Operațiune | Notă contabilă |
|---|---|
| Descărcarea produsului | 607 = 371 |
| Factura | 4111 = 704 (servicii), 4111 = 707 (mărfuri), 4111 = 4427 (TVA) |

La TVA la încasare, factura folosește 4428 în loc de 4427.

Contul de venit vine din categoria produsului. Verificați pe factură că serviciile folosesc 704, nu 707. Dacă nu, nu confirmați factura. Cereți contabilului să corecteze contul de venituri pe categoria serviciului.

Recomandat: facturați în aceeași lună cu lucrarea. Termenul legal este ziua 15 a lunii următoare. Dacă factura rămâne pentru luna următoare, anunțați contabilul înainte de închiderea lunii. Venitul și TVA aparțin lunii lucrării.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați pornit sau oprit cronometrul cu întârziere. | Corectați timpul la **Timp consumat** sau în pagina **Fișe de pontaj**. |
| Sarcina este **Sub garanție?**. | Bifați înainte de finalizare. Odoo pune prețul 0. Piesele se scad totuși din stoc și costul lor rămâne cheltuiala firmei (607 = 371). Folosiți opțiunea numai pentru garanția acordată de firma dumneavoastră. Dacă plătește producătorul, întrebați contabilul. |
| Piesa este inclusă în prețul lucrării. | Lăsați piesa pe sarcină, cu preț 0 pe comandă. Prețul serviciului trebuie să includă piesa. Nu bifați **Sub garanție?**. |
| Sarcina nu are comandă de vânzare. | La finalizare, Odoo creează comanda, dacă există timp sau produse. |
| Clientul nu este de față. | Trimiteți raportul cu **Trimite raport**, fără semnătură. |

**Proces:** FS003
