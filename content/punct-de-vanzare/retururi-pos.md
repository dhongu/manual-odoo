# Retururi în magazin

Când clientul aduce marfa înapoi, casierul face returul pornind de la comanda inițială. Odoo emite factura de retur pe numele clientului, cu trimitere la bonul inițial, iar marfa se întoarce în stoc.

## Înainte de a începe

- În **Punct de vânzare → Configurare → Setări**, secțiunea **Facturarea retururilor (RO)**, bifați **Factură de retur automată** ①.
- Lăsați bifată opțiunea **Client obligatoriu la retur** ②, deoarece factura de retur se emite pe numele unei persoane.
- Dacă vreți ca aceste facturi să aibă o numerotare separată, alegeți **Jurnal facturi de retur** ③.
- Verificați că pe contactul clientului sunt completate țara, județul, orașul și strada.

![Setările Facturarea retururilor cu factura automată și clientul obligatoriu](images/ret_00_setari_retur.png)

:::{important}
Porniți ambele opțiuni. Fără factura automată, returul se înregistrează, dar rămâne fără factură.
:::

## 1. Alegeți comanda și cantitatea

- La casă, apăsați **Comenzi**, alegeți filtrul **Plătit** și selectați comanda inițială ①.
- Selectați produsul returnat ② și introduceți cantitatea pe care o aduce clientul.
- Apăsați **Retur** ③ pentru a trece la restituirea banilor.

![Comanda inițială în lista de la casă, cu o cană aleasă pentru retur](images/ret_01_alegere.png)

## 2. Alegeți clientul și restituiți banii

- Apăsați **Client** ① și alegeți persoana care returnează marfa.
- Verificați că **Factură** este bifată ②, ca Odoo să emită și factura de retur.
- Alegeți metoda de plată ③, dar dați banii numai după ce Odoo acceptă returul.
- Apăsați **Validează** ④ pentru a încheia returul.

![Ecranul de plată cu suma negativă, clientul și factura activată](images/ret_02_plata.png)

Odoo afișează suma restituită, cu semnul minus, iar **Continuați** vă duce la comanda următoare. Contactul folosit pentru vânzări anonime nu poate primi o factură de retur, deci alegeți sau creați persoana reală.

:::{important}
Verificați contactul înainte de validare, deoarece după retur clientul comenzii nu se mai poate schimba de la casă.
:::

## 3. Completați contactul, dacă lipsesc date

Când adresa clientului este incompletă, Odoo refuză returul și arată ce lipsește: țara, județul, orașul sau strada. Mesajul apare după validare, peste ecranul **Valoare plătită**.

![Mesajul care arată că pe contact lipsesc țara, județul, orașul și strada](images/ret_03_contact_incomplet.png)

- Apăsați **Ok**, apoi completați adresa pe fișa clientului.
- La casă, apăsați **Comenzi** și alegeți filtrul **Activ**, unde returul a rămas neterminat.
- Selectați returul, apăsați **Încarcă comanda**, apoi apăsați din nou **Validează**.

:::{important}
Nu faceți un retur nou pentru aceeași marfă. Până la validarea celui vechi, factura de retur nu este emisă, chiar dacă ați dat deja banii clientului.
:::

## 4. Întocmiți documentele returului

Pe lângă factura de retur, dosarul cuprinde documentele care arată că marfa și banii au fost predați.

- La fiecare retur, întocmiți nota de recepție și constatare de diferențe, pe baza bonului inițial.
- Dacă restituiți banii în numerar, întocmiți și dispoziția de plată, pe care o semnează clientul.
- Puneți la dosar nota de recepție, factura de retur și dispoziția de plată.

Dacă opțiunea este pornită în setări, Odoo trimite casei de marcat suma scoasă în numerar. La returul cu cardul nu se trimite nimic. Documentul scos de aparat nu înlocuiește dispoziția de plată.

:::{warning}
Restituiți în numerar cel mult 5.000 lei unei firme și 10.000 lei unei persoane fizice. Ce depășește aceste sume se restituie prin bancă.
:::

## 5. Verificați factura și stocul

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și alegeți comanda care are **RETUR** în nume.
- Apăsați butonul **Factură** ① pentru a deschide factura de retur.

![Comanda de retur cu butonul Factură și comanda returnată](images/ret_04_comanda_retur.png)

- Verificați că factura arată numărul bonului inițial, prin care returul se leagă de vânzare.
- Apăsați **Trimite** pentru a trimite factura în e-Factura, inclusiv când clientul este persoană fizică.

![Nota de credit client cu linia returnată și referința la bonul inițial](images/ret_05_factura_retur.png)

Butonul **Ridicări** de pe comandă arată intrarea mărfii în stoc. Dacă marfa este deteriorată, mutați-o apoi la rebut, ca să nu fie vândută din nou.

## 6. Emiteți facturile rămase

Acest pas este pentru contabil și privește retururile făcute fără factură.

- În lista **Comenzi**, deschideți filtrele ① și alegeți **Retururi fără factură** ②.

![Filtrul Retururi fără factură în lista de comenzi](images/ret_06_filtru.png)

- Verificați că fiecare comandă din listă are client, apoi selectați comenzile ①, fără cele anulate.
- Apăsați **Acțiuni** ②, apoi **Emite facturile de retur** ③.

![Meniul Acțiuni cu opțiunea Emite facturile de retur](images/ret_07_actiune.png)

- Reîncărcați lista și verificați că fiecare comandă are acum factură.

:::{important}
Factura emisă ulterior primește data de azi, nu data returului. Nu schimbați data facturii, ci scrieți data returului ca mențiune. Dacă returul este din altă lună, anunțați contabilul.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Clientul renunță înainte de plată | Nu este retur, deoarece bonul nu a fost emis. Apăsați **⋮**, apoi **Anulează comanda**. |
| Casierul a greșit un bon, iar clientul este prezent | Casa de marcat nu anulează un bon emis. Faceți retur, apoi vânzarea corectă cu bon nou, și păstrați bonul greșit. |
| Casierul a greșit un bon, iar clientul a plecat | Nu faceți retur. Păstrați bonul greșit, dacă îl aveți, și anunțați contabilul. |
| Renunțați la un retur neterminat | Dacă nu ați dat banii, ștergeți returul din lista **Comenzi**, filtrul **Activ**. Dacă i-ați dat deja, nu îl ștergeți: completați adresa și validați-l. |
| Returul nu apare pe raportul Z | Este normal, deoarece retururile nu se emit pe casa de marcat (vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md)). |
| Clientul schimbă marfa | Faceți returul și vânzarea nouă ca două operațiuni separate, fiecare cu documentele ei. |
| Vânzarea inițială a avut factură | Returul se face la fel, iar Odoo emite nota de credit pentru factura inițială. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)

**Proces:** PS008
