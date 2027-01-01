# Retururi în magazin

Când clientul aduce marfa înapoi, casierul face returul din comanda inițială. Odoo emite factura de retur pe numele clientului, cu trimitere la bonul inițial.

## Înainte de a începe

- În **Punct de vânzare → Configurare → Setări**, secțiunea **Facturarea retururilor (RO)**, bifați **Factură de retur automată** ①.
- Lăsați bifată opțiunea **Client obligatoriu la retur** ②.
- Opțional, alegeți **Jurnal facturi de retur** ③.
- Contactul clientului are țara, județul, orașul și strada.

![Setările Facturarea retururilor cu factura automată și clientul obligatoriu](images/ret_00_setari_retur.png)

**Atenție:** porniți-le pe amândouă. Fără factură automată, returul rămâne fără factură.

## 1. Alegeți comanda și cantitatea

- La casă, apăsați **Comenzi**, alegeți filtrul **Plătit** și comanda inițială ①.
- Selectați produsul ② și introduceți cantitatea returnată.
- Apăsați **Retur** ③.

![Comanda inițială în lista de la casă, cu o cană aleasă pentru retur](images/ret_01_alegere.png)

## 2. Alegeți clientul și restituiți banii

- Apăsați **Client** ① și alegeți persoana care returnează marfa.
- Verificați că **Factură** este bifată ②.
- Alegeți metoda de plată ③ prin care restituiți banii.
- Apăsați **Validează** ④.

![Ecranul de plată cu suma negativă, clientul și factura activată](images/ret_02_plata.png)

Odoo afișează **Rambursare inițiată**. Contactul pentru vânzări anonime nu poate primi o factură de retur.

**Atenție:** verificați contactul înainte de validare. După retur, clientul comenzii nu se mai schimbă de la casă.

## 3. Completați contactul, dacă lipsesc date

Odoo refuză returul și arată datele care lipsesc: țara, județul, orașul sau strada. Mesajul poate fi în engleză.

![Mesajul care arată că pe contact lipsesc țara, județul, orașul și strada](images/ret_03_contact_incomplet.png)

- Apăsați **Ok**, apoi deschideți clientul și completați adresa.
- Apăsați din nou **Validează**.

## 4. Întocmiți documentele returului

- La fiecare retur, întocmiți nota de recepție și constatare de diferențe, pe baza bonului inițial.
- La returul în numerar, întocmiți și dispoziția de plată. Cereți semnătura clientului pe ea.
- Puneți la dosar nota de recepție, factura de retur și dispoziția de plată.

Dacă opțiunea este pornită, Odoo trimite casei de marcat suma scoasă în numerar. La returul cu cardul nu se trimite nimic.

**Atenție:** restituiți în numerar cel mult 5.000 lei unei firme și 10.000 lei unei persoane fizice. Restul se restituie prin bancă.

## 5. Verificați factura și stocul

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și comanda cu **RETUR** în nume.
- Apăsați butonul **Factură** ①.

![Comanda de retur cu butonul Factură și comanda returnată](images/ret_04_comanda_retur.png)

Factura de retur arată numărul bonului inițial.

- Apăsați **Trimite** pentru a trimite factura în e-Factura, și când clientul este persoană fizică.

![Nota de credit client cu linia returnată și referința la bonul inițial](images/ret_05_factura_retur.png)

Butonul **Ridicări** de pe comandă arată intrarea mărfii în stoc. Dacă marfa este deteriorată, mutați-o apoi la rebut.

## 6. Emiteți facturile rămase

Acest pas este pentru contabil, la retururile făcute fără factură.

- În lista **Comenzi**, deschideți filtrele ① și alegeți **Retururi fără factură** ②.

![Filtrul Retururi fără factură în lista de comenzi](images/ret_06_filtru.png)

- Verificați că fiecare comandă are client, apoi selectați comenzile ①.
- Apăsați **Acțiuni** ②, apoi **Emite facturile de retur** ③.

![Meniul Acțiuni cu opțiunea Emite facturile de retur](images/ret_07_actiune.png)

- Reîncărcați lista și verificați factura pe fiecare comandă.

**Atenție:** factura emisă ulterior primește data de azi, nu data returului. Nu schimbați data facturii. Scrieți data returului ca mențiune pe factură. Dacă returul este din altă lună, anunțați contabilul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul renunță înainte de plată | Nu este retur. Apăsați **⋮**, apoi **Anulează comanda**. |
| Casierul a greșit un bon, iar clientul este prezent | Casa de marcat nu anulează bonul. Faceți retur, apoi vânzarea corectă cu bon nou. Păstrați bonul greșit. |
| Casierul a greșit un bon, iar clientul a plecat | Nu faceți retur. Păstrați bonul greșit, dacă îl aveți, și anunțați contabilul. |
| Returul și raportul Z | Retururile nu se emit pe casa de marcat (vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)). |
| Clientul schimbă marfa | Faceți returul și vânzarea nouă ca două operațiuni separate. |
| Vânzarea inițială a avut factură | Returul se face la fel. Odoo emite nota de credit pentru factura inițială. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)

**Proces:** PS008
