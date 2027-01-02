# Garanția SGR: vânzare, returnare și decontare

Magazinele care vând băuturi în ambalaje cu garanție încasează câte 0,50 lei pentru fiecare ambalaj și îi restituie la returnare. Odoo adaugă garanția automat la vânzare și la achiziție, separat de prețul mărfii, deoarece ea nu este venit și nu are TVA.

## Înainte de a începe

- Firma este înscrisă la administratorul sistemului de garanție (RetuRO).
- Produsele sunt ținute în Odoo la bucată, nu la bax, ca numărul de ambalaje să iasă corect.
- Contabilul a confirmat conturile folosite pentru garanții.

## 1. Verificați setările

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Sistem Garanție-Returnare (SGR)**.
- Verificați **Articol SGR** ①, adică produsul cu prețul de 0,50 lei pe care Odoo îl adaugă pe documente.
- Verificați conturile pentru garanțiile încasate ②, plătite ③ și de recuperat ④.
- Alegeți partenerul RetuRO ⑤, cu care se face decontarea, și verificați taxa SGR ⑥.

![Setările SGR cu articolul, conturile, partenerul RetuRO și taxa](images/sgr_01_setari.png)

## 2. Marcați produsele cu ambalaj

Odoo adaugă garanția numai la produsele pe care le marcați, deci treceți prin toate băuturile cu ambalaj SGR.

- Deschideți produsul, fila **Vânzări**, grupul **Linie suplimentară**.
- La **Produs suplimentar** ①, alegeți articolul SGR.
- La **Cantitate suplimentară** ②, completați numărul de ambalaje pe unitatea vândută.

![Apa minerală cu articolul SGR la produs suplimentar și cantitatea 1](images/sgr_02_produs.png)

Cantitatea este 1 la o sticlă și 6 la un pachet de șase sticle ținut ca un singur produs.

## 3. Legați taxa SGR de casa de marcat

- Deschideți **Contabilitate → Configurare → Taxe** și alegeți taxa SGR.
- Verificați că valoarea ei este 0 ①, deoarece garanția nu are TVA.
- Completați **Cod ECR** ② cu poziția rezervată garanției pe casa de marcat.

![Taxa SGR cu valoarea zero și codul pentru casa de marcat](images/sgr_03_taxa.png)

:::{important}
Nu folosiți aceeași poziție și pentru alte vânzări fără TVA, de exemplu taxarea inversă, deoarece sumele s-ar amesteca pe raportul Z.
:::

După schimbare, închideți și redeschideți casa, ca punctul de vânzare să preia codul nou.

## 4. Vindeți produsul

- Adăugați produsul ① pe comandă, la casă sau într-o comandă de vânzare.
- Verificați linia de garanție ②, pe care Odoo o adaugă singur sub produs.

![Șase sticle de apă la casă, cu linia de garanție de 3 lei](images/sgr_04_vanzare.png)

La șase sticle, garanția este 6 × 0,50 = 3,00 lei. Ea intră în totalul plătit de client, dar nu în baza de TVA.

![Comanda cu linia garanției SGR, cu taxa ei separată](images/sgr_05_comanda.png)

Pe o factură scrisă direct, fără comandă, linia de garanție nu apare automat și trebuie să o adăugați dumneavoastră.

:::{important}
Garanția nu se reduce, dar Odoo nu o protejează de reduceri. Creați promoțiile și listele de prețuri cu reguli pe produse sau categorii, fără articolul SGR.
:::

## 5. Cumpărați produsul

Și furnizorul vă cere garanția pentru fiecare ambalaj, iar Odoo o urmărește separat de marfă.

- Faceți comanda de achiziție, pe care Odoo adaugă linia de garanție, calculată la numărul de sticle.
- Recepționați marfa și înregistrați factura furnizorului.
- Comparați garanția de pe factura primită cu linia din Odoo.

Garanția plătită furnizorului nu intră în costul mărfii, deci nu schimbă adaosul produsului.

## 6. Înregistrați ambalajele returnate

Folosiți acest pas dacă magazinul primește ambalaje de la clienți și le restituie garanția.

:::{important}
Nu primiți ambalaje fără marcajul SGR, deformate sau negolite.
:::

- Deschideți **Contabilitate → Contabilitate → Returnare ambalaje SGR**.
- Alegeți **Restituire în numerar** sau **Notă de credit către client** ①, după modul în care dați banii înapoi.
- Verificați articolul SGR ② și completați numărul de ambalaje primite ③.
- Alegeți jurnalul casei din care restituiți banii ④ și apăsați **Creează ciorna** ⑤.
- Verificați nota creată și apăsați **Postează**.

![Fereastra Returnare ambalaje SGR cu patru ambalaje restituite în numerar](images/sgr_06_returnare.png)

Returnarea ambalajului nu este retur de marfă, deci nu schimbă veniturile magazinului.

## 7. Înregistrați autofactura RetuRO

RetuRO emite în numele magazinului o autofactură cu garanțiile restituite clienților și cu tariful de gestionare care vi se cuvine.

- Deschideți **Contabilitate → Contabilitate → Autofactură RetuRO**.
- Completați numărul autofacturii primite ①.
- Comparați garanțiile de recuperat din Odoo ② cu cele de pe autofactură ③.
- Completați **Tarif de gestionare (fără TVA)** ④ cu suma de pe autofactură.
- Lăsați bifat **Regularizare garanții** ⑤ și apăsați **Creează nota în ciornă** ⑥.

![Fereastra Autofactură RetuRO cu garanțiile, tariful și regularizarea](images/sgr_07_autofactura.png)

- Verificați nota împreună cu contabilul, apoi postați-o.

Încasarea banilor de la RetuRO se înregistrează separat, din extrasul de cont.

## 8. Verificați soldurile

- Deschideți **Contabilitate → Raportare → Situație ambalaje SGR** și alegeți luna.
- Verificați ambalajele intrate, ieșite, returnate și decontate.

![Situația ambalajelor SGR cu intrările, ieșirile și returnările lunii](images/sgr_08_situatie.png)

Raportul **Sold SGR** completează situația cu garanțiile rămase pe fiecare partener.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Linia de garanție nu apare | Verificați **Produs suplimentar** pe fișa produsului, apoi reîncărcați datele la casă. |
| Garanția apare cu TVA | Scoateți taxele de furnizor de pe articolul SGR și verificați taxa lui de vânzare. |
| Clientul returnează mai multe ambalaje decât a cumpărat | Situația este normală, deoarece ambalajele pot veni din alte magazine. Garanția se recuperează de la RetuRO. |
| Autofactura diferă de soldul din Odoo | Treceți valoarea de pe autofactură. Diferența o analizează contabilul. |
| Clientul cere garanția prin voucher | Clientul poate alege numerar sau voucher. Voucherul se înregistrează de contabil. |
| Clientul returnează marfa neconsumată | Faceți retur de marfă (vedeți [Retururi în magazin](../punct-de-vanzare/retururi-pos.md)) și returnați și linia garanției. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](../punct-de-vanzare/bon-pos.md)
- [Taxarea inversă la vânzarea din magazin](taxare-inversa.md)

**Proces:** VM003
