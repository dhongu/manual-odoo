# Înregistrare avans client pe pro-formă

Clientul primește o factură pro-formă și plătește un avans înainte de livrare. Pro-forma nu este document fiscal și nu creează notă contabilă.

După încasare emiteți o factură de avans, cel târziu în ziua de 15 a lunii următoare. TVA se datorează pentru luna încasării, chiar dacă factura are o dată ulterioară.

Apoi livrați și emiteți factura finală, din care Odoo scade avansul.

## Înainte de a începe

- În **Vânzări → Configurare → Setări**, opțiunea **Factură proformă** este bifată.
- În **Contabilitate → Configurare → Setări**, **Cont plată în avans** este completat cu contul avansurilor de la clienți.
- Clientul are o adresă de e-mail.

## 1. Creați oferta și trimiteți pro-forma

- Deschideți **Vânzări** și apăsați **Nou(ă)**.
- Selectați clientul, adăugați produsele și salvați.
- Apăsați **Trimiteți factură PRO-FORMA**.

![Oferta salvată, cu butonul Trimiteți factură PRO-FORMA încadrat](images/apf_01_oferta.png)

Butonul nu mai apare după ce comanda are o factură.

Odoo deschide fereastra de e-mail, cu fișierul PDF atașat.

- Verificați destinatarul și fișierul atașat.
- Apăsați **Trimite**.

:::{note}
E-mailul pleacă la client numai după **Trimite**. Dacă nu vreți să-l trimiteți, apăsați **Abandonează**.
:::

![Fereastra de e-mail, cu fișierul PRO-FORMA atașat și butonul Trimite](images/apf_02_fereastra_email.png)

## 2. Identificați încasarea

Când banii ajung în cont, căutați tranzacția.

- Deschideți **Contabilitate → Tablou de bord**.
- Pe cardul băncii, apăsați **Tranzacții**.
- Găsiți tranzacția după client și după numărul ofertei.

Extrasul vine de regulă din sincronizarea bancară sau dintr-un fișier importat. Pentru o probă, apăsați **Nou(ă)** și completați tranzacția.

## 3. Confirmați comanda

- Deschideți oferta în **Vânzări**.
- Apăsați **Confirmă**.

Odoo creează livrarea.

## 4. Emiteți factura de avans

- În comandă, apăsați **Crează factura**.
- Selectați **Plată în avans (valoare fixă)**.
- Completați **Suma avansului (fix)** cu suma încasată, cu TVA inclus.
- Apăsați **Creează ciornă**.

![Fereastra de facturare, cu avansul fix de 200 lei](images/apf_06_avans.png)

- Dacă factura are altă dată decât încasarea, treceți pe ea și data încasării.

:::{warning}
Odoo înregistrează TVA la data facturii. Dacă factura este din luna următoare încasării, anunțați contabilul înainte de confirmare.
:::

- Verificați factura și apăsați **Confirmă**. Transmiteți-o în RO e-Factura în cel mult 5 zile lucrătoare.

Factura are o singură linie, pe contul avansurilor.

![Factura de avans confirmată, cu linia pe contul 419000](images/apf_07_factura_avans.png)

## 5. Legați încasarea de factura de avans

- În lista de tranzacții, pe rândul încasării, apăsați **Reconciliază**.

![Tranzacția de 200 lei, cu butonul Reconciliază](images/apf_08_reconciliaza.png)

- Bifați linia cu suma facturii de avans, **200,00 lei**.
- Apăsați **Selectează**.

:::{important}
Fereastra arată și linia **Avans**, cu minus. Nu o bifați, deoarece ea ține evidența avansului până la factura finală.
:::

![Lista de potrivit, cu linia de 200 lei bifată și butonul Selectează](images/apf_09_selectare_factura.png)

Factura de avans devine **Plătit**.

## 6. Livrați produsele

- În comandă, apăsați **Livrare**.
- Verificați cantitățile și apăsați **Validează**.

![Livrarea, cu butonul Validează](images/apf_10_livrare.png)

## 7. Emiteți factura finală

- În comandă, apăsați **Crează factura**.
- Selectați **Factură normală** și apăsați **Creează ciornă**.

![Fereastra de facturare, cu Factură normală și 200 lei deja facturați](images/apf_11_factura_finala_fereastra.png)

- Verificați secțiunea **Avansuri**, cu linia cu minus.
- Apăsați **Confirmă**.

![Factura finală, cu avansul scăzut și totalul de 405 lei](images/apf_12_factura_finala.png)

Clientul mai are de plătit 405 lei: 605 lei minus avansul de 200 lei. Încasarea diferenței se reconciliază la fel, din tranzacții.

## Note contabile din exemplu

| Operațiune | Debit | Credit | Sumă |
|---|---|---|---|
| Factura de avans | 4111 | 419 | 165,29 lei |
| Factura de avans, TVA | 4111 | 4427 | 34,71 lei |
| Încasarea avansului | 5121 | 4111 | 200,00 lei |
| Factura finală, vânzarea | 4111 | 707 | 500,00 lei |
| Factura finală, stornarea avansului | 4111 | 419 | -165,29 lei |
| Factura finală, TVA rămasă | 4111 | 4427 | 70,29 lei |

Livrarea înregistrează și costul mărfii: debit 607, credit 371.

Soldul avansului pe contul 419 este zero. Odoo nu reconciliază singur cele două linii de pe 419. Contabilul le reconciliază manual.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul plătește mai puțin sau mai mult decât avansul cerut. | Emiteți factura de avans pentru suma încasată. |
| Livrarea se face în aceeași zi cu încasarea. | Nu mai emiteți factură de avans. Emiteți factura finală și reconciliați încasarea cu ea. |
| Livrarea se face în altă zi, dar în aceeași lună. | Stabiliți cu contabilul dacă factura finală ajunge. TVA se datorează de la încasare. |
| Firma aplică TVA la încasare. | Pentru o factură emisă înainte de încasare, TVA stă pe 4428 până la încasare. Verificați taxa cu contabilul. |
| Vânzarea nu mai are loc. | Stornați factura de avans cu aceeași cotă de TVA și returnați banii. Verificați cu contabilul. |
| Butonul pro-formă lipsește. | Verificați opțiunea **Factură proformă** și dacă există deja o factură. |

**Proces:** CB008
