# Comandă de vânzare abonament

O ofertă cu un produs recurent și cu un plan devine abonament la confirmare. Odoo facturează apoi la fiecare perioadă.

## Înainte de a începe

- Există un produs de abonament (vedeți [Configurare produse](configurare-produse.md)).
- Există un plan recurent (vedeți [Configurare plan recurent](configurare-plan-recurent.md)).
- Contabilul a verificat contul pentru veniturile amânate, cum arată secțiunea următoare.

## Verificați contul de venituri amânate

Când perioada facturată trece în altă lună, Odoo împarte venitul pe luni. Folosește contul din setări.

- Deschideți **Contabilitate → Configurare → Setări**, blocul **Conturi implicite**.
- La **Înregistrări de venituri amânate**, verificați **Cont**. Contul corect este 472 Venituri înregistrate în avans.

![Setarea Înregistrări de venituri amânate, cu contul 472 încadrat](images/cab_09_cont_amanare.png)

:::{important}
În Odoo standard, contul propus la instalare poate fi greșit, de exemplu un cont din grupa 16. Localizarea Terrabit pentru venituri și cheltuieli în avans stabilește singură contul corect. În ambele cazuri, verificați contul înainte de prima factură. Setarea cere drepturi de contabilitate.
:::

Lista arată numai conturile de tip **Datorii Curente**. Dacă 472 lipsește din listă, cereți contabilului să stabilească tipul contului.

## 1. Creați oferta

- Deschideți **Abonamente → Abonamente → Oferte**.
- Apăsați **Nou(ă)**.

Puteți crea oferta și din **Vânzări** sau **CRM**.

![Meniul Oferte și butonul Nou(ă)](images/cab_01_oferta_noua.png)

## 2. Alegeți clientul și planul

- Alegeți **Client**.
- Adăugați produsul recurent. Câmpul **Plan recurent** apare după aceea.
- Alegeți **Plan recurent**.
- Dacă abonamentul are o dată de final, completați **Până la**.

**Expirare** este altceva: arată până când este valabilă oferta.

![Clientul, planul recurent și data de final](images/cab_02_client_plan.png)

## 3. Verificați liniile

Completați cantitatea și verificați prețul și taxa.

![Linia cu produsul de abonament și totalul](images/cab_03_produse.png)

## 4. Trimiteți și confirmați

- Pentru a trimite oferta prin e-mail, apăsați **Trimite**.
- Când clientul acceptă, apăsați **Confirmă**.

![Butoanele Trimite și Confirmă](images/cab_04_confirmare.png)

Comanda primește starea **În desfășurare**. Odoo completează **Următoarea factură client**.

## 5. Facturați

Odoo facturează singur abonamentele scadente, printr-o acțiune programată zilnică.

:::{warning}
Acțiunea programată confirmă factura și o trimite clientului prin e-mail, fără să vă întrebe. Verificați datele înainte de scadență.
:::

E-mailul nu înlocuiește e-Factura. Transmiteți factura în SPV în cel mult 5 zile lucrătoare de la emitere, și pentru firme, și pentru persoane fizice. Verificați **Stare E-Factura** pe fiecare factură.

Puteți factura și manual:

- Apăsați **Crează factura**.
- Alegeți **Factură normală** și apăsați **Creează ciornă**.

![Abonamentul activ, cu data următoarei facturi](images/cab_05_abonament_activ.png)

- Verificați data facturii, perioada, contul și taxa de pe linie.
- Apăsați **Confirmă**.
- Apăsați **Trimite**. Verificați că este bifată **Trimite E-Factura către SPV**.

![Fereastra de trimitere a facturii, cu bifa Trimite E-Factura către SPV](images/cab_10_trimite_efactura.png)

:::{important}
Confirmarea înregistrează factura în contabilitate. Cât timp factura este ciornă, acțiunea programată sare peste abonament.
:::

![Ciorna facturii cu perioada abonamentului](images/cab_06_factura_ciorna.png)

Exemplu pentru un serviciu de 200 lei plus TVA 21%, cu perioada în aceeași lună cu factura. Conturile depind de configurare, deci confirmați-le cu contabilul.

| Cont | Debit | Credit |
|---|---:|---:|
| 4111 Clienți | 242,00 | |
| 704 Venituri din servicii prestate | | 200,00 |
| 4427 TVA colectată | | 42,00 |

Dacă perioada trece în altă lună, Odoo face și note de amânare. Venitul trece prin contul 472 și revine în 704 în fiecare lună. Exemplu: un abonament anual de 2.000 lei, facturat integral, aduce în venituri câte 166,67 lei pentru fiecare lună întreagă.

TVA nu se împarte pe luni. TVA se datorează integral la data facturii. Regula diferă la TVA la încasare.

După facturare, **Următoarea factură client** trece la perioada următoare. Butonul **Facturi** arată facturile abonamentului.

![Data următoarei facturi și butonul Facturi](images/cab_07_urmatoarea_factura.png)

## 6. Modificați, reînnoiți sau închideți

- **Vânzare suplimentară**: adăugați produse sau cantități pe abonament. Odoo calculează prețul numai pentru zilele rămase până la următoarea factură.
- **Reînnoire**: Odoo creează o ofertă nouă, care începe la data următoarei facturi.
- **Închide**: alegeți data și **Motiv**, apoi apăsați **Trimite** din fereastră.

:::{important}
La închidere, Odoo nu returnează singur suma pentru zilele nefolosite. Dacă ați convenit returnarea, faceți o notă de credit din factura inițială, numai pentru perioada neprestată. Păstrați taxa din factura inițială. Transmiteți nota și în e-Factura, apoi verificați **Următoarea factură client**.
:::

![Butoanele Vânzare suplimentară, Reînnoire și Închide](images/cab_08_reinnoire_inchidere.png)

## Cazuri speciale

| Situație | Ce se întâmplă |
|---|---|
| Data **Până la** este atinsă | Odoo închide abonamentul prin acțiune programată. |
| Factura rămâne neplătită peste termenul din **Închidere automată** | Odoo închide abonamentul. Factura rămâne de încasat. |
| Clientul are card salvat | Odoo încearcă încasarea automată; aceasta cere un procesator de plăți. |

**Proces:** AB003
