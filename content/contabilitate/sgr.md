# Garanția SGR: vânzare, returnare și decontare

Garanția de 0,50 lei pentru un ambalaj se adaugă automat la vânzare și la achiziție. Ea nu este venit și nu are TVA. Articolul este pentru magazinele care vând băuturi în ambalaje cu garanție.

## Înainte de a începe

- Firma este înscrisă la administratorul sistemului de garanție (RetuRO).
- Produsele sunt ținute la bucată, nu la bax.
- Contabilul a confirmat conturile garanției.

## 1. Verificați setările

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Sistem Garanție-Returnare (SGR)**.
- Verificați **Articol SGR** ①, cu prețul de 0,50 lei.
- Verificați conturile pentru garanțiile încasate ②, plătite ③ și de recuperat ④.
- Alegeți partenerul RetuRO ⑤ și verificați taxa SGR ⑥.

![Setările SGR cu articolul, conturile, partenerul RetuRO și taxa](images/sgr_01_setari.png)

## 2. Marcați produsele cu ambalaj

- Deschideți produsul, fila **Vânzări**, grupul **Linie suplimentară**.
- La **Produs suplimentar** ①, alegeți articolul SGR.
- La **Cantitate suplimentară** ②, completați numărul de ambalaje pe unitate.

![Apa minerală cu articolul SGR la produs suplimentar și cantitatea 1](images/sgr_02_produs.png)

Cantitatea este 1 la o sticlă și 6 la un pachet de șase sticle ținut ca un singur produs.

## 3. Legați taxa SGR de casa de marcat

- Deschideți **Contabilitate → Configurare → Taxe** și taxa SGR.
- Verificați că valoarea este 0 ①.
- Completați **Cod ECR** ② cu poziția rezervată garanției pe casa de marcat.

![Taxa SGR cu valoarea zero și codul pentru casa de marcat](images/sgr_03_taxa.png)

**Atenție:** nu folosiți aceeași poziție și pentru alte vânzări fără TVA, de exemplu taxarea inversă. Pe raportul Z, sumele s-ar amesteca.

După schimbare, închideți și redeschideți casa.

## 4. Vindeți produsul

- Adăugați produsul ① pe comandă, la casă sau într-o comandă de vânzare.
- Verificați linia de garanție ②.

![Șase sticle de apă la casă, cu linia de garanție de 3 lei](images/sgr_04_vanzare.png)

La șase sticle, garanția este 6 × 0,50 = 3,00 lei. Ea intră în totalul plătit, dar nu în baza de TVA.

![Comanda cu linia garanției SGR, cu taxa ei separată](images/sgr_05_comanda.png)

Pe o factură scrisă direct, fără comandă, adăugați singur linia de garanție.

**Atenție:** nu aplicați reduceri pe garanție. Dacă aveți promoții la casă, excludeți articolul SGR din ele.

## 5. Cumpărați produsul

- Faceți comanda de achiziție. Odoo adaugă linia de garanție, calculată la numărul de sticle.
- Recepționați marfa și înregistrați factura furnizorului.
- Comparați garanția de pe factură cu linia din Odoo.

Garanția plătită furnizorului nu intră în costul mărfii.

## 6. Înregistrați ambalajele returnate

Folosiți acest pas dacă magazinul primește ambalaje și restituie garanția.

**Atenție:** nu primiți ambalaje fără marcajul SGR, deformate sau negolite.

- Deschideți **Contabilitate → Contabilitate → Returnare ambalaje SGR**.
- Alegeți **Restituire în numerar** sau **Notă de credit către client** ①.
- Verificați articolul SGR ② și completați numărul de ambalaje ③.
- Alegeți jurnalul casei ④ și apăsați **Creează ciorna** ⑤.
- Verificați nota și apăsați **Postează**.

![Fereastra Returnare ambalaje SGR cu patru ambalaje restituite în numerar](images/sgr_06_returnare.png)

Returnarea ambalajului nu este retur de marfă și nu schimbă veniturile.

## 7. Înregistrați autofactura RetuRO

RetuRO emite în numele magazinului o autofactură cu garanțiile restituite și cu tariful de gestionare.

- Deschideți **Contabilitate → Contabilitate → Autofactură RetuRO**.
- Completați numărul autofacturii ①.
- Comparați garanțiile de recuperat ② cu cele de pe autofactură ③.
- Completați **Tarif de gestionare (fără TVA)** ④.
- Lăsați bifat **Regularizare garanții** ⑤ și apăsați **Creează nota în ciornă** ⑥.

![Fereastra Autofactură RetuRO cu garanțiile, tariful și regularizarea](images/sgr_07_autofactura.png)

- Verificați nota împreună cu contabilul, apoi postați-o.

Încasarea de la RetuRO se înregistrează din extrasul de cont.

## 8. Verificați soldurile

- Deschideți **Contabilitate → Raportare → Situație ambalaje SGR** și alegeți luna.
- Verificați ambalajele intrate, ieșite, returnate și decontate.

![Situația ambalajelor SGR cu intrările, ieșirile și returnările lunii](images/sgr_08_situatie.png)

Raportul **Sold SGR** arată garanțiile pe fiecare partener.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Linia de garanție nu apare | Verificați **Produs suplimentar** pe produs și reîncărcați datele la casă. |
| Garanția apare cu TVA | Scoateți taxele de furnizor de pe articolul SGR și verificați taxa de vânzare. |
| Clientul returnează mai multe ambalaje decât a cumpărat | Situația este normală. Garanția se recuperează de la RetuRO. |
| Autofactura diferă de soldul din Odoo | Treceți valoarea de pe autofactură. Diferența o analizează contabilul. |
| Clientul cere garanția prin voucher | Clientul poate alege numerar sau voucher. Voucherul se înregistrează de contabil. |
| Clientul returnează marfa neconsumată | Faceți retur de marfă (vedeți [Retururi în magazin](../punct-de-vanzare/retururi-pos.md)) și returnați și linia garanției. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](../punct-de-vanzare/bon-pos.md)
- [Taxarea inversă la vânzarea din magazin](taxare-inversa.md)

**Proces:** VM003
