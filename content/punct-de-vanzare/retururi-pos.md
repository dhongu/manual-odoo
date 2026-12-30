# Retururi în magazin

Când clientul aduce marfa înapoi, casierul face returul din comanda inițială. Odoo emite factura de retur pe numele clientului, cu trimitere la bonul inițial.

## Înainte de a începe

- În **Punct de vânzare → Configurare → Setări**, secțiunea **Facturarea retururilor (RO)**, bifați **Factură de retur automată**.
- Lăsați bifată opțiunea **Client obligatoriu la retur**.
- Opțional, alegeți **Jurnal facturi de retur**.
- Contactul clientului are țara, județul, orașul și strada.

![Setările Facturarea retururilor cu factura automată și clientul obligatoriu](images/ret_00_setari_retur.png)

**Atenție:** porniți-le pe amândouă. Fără factură automată, returul rămâne fără factură.

## 1. Alegeți comanda și cantitatea

- În punctul de vânzare, apăsați **Comenzi**, alegeți filtrul **Plătit** și comanda inițială.
- Selectați produsul și introduceți cantitatea returnată.
- Apăsați **Retur**.

![Comanda inițială în lista din punctul de vânzare, cu o cană aleasă pentru retur](images/ret_01_alegere.png)

## 2. Alegeți clientul și restituiți banii

- Apăsați **Client** și alegeți persoana care returnează marfa.
- Alegeți metoda de plată prin care restituiți banii.
- Apăsați **Validează**.

![Ecranul de plată cu suma negativă, clientul cerut și factura activată](images/ret_02_plata.png)

Contactul pentru vânzări anonime nu poate primi o factură de retur.

**Atenție:** verificați contactul înainte de retur. După retur, butonul **Client** nu permite schimbarea clientului pe acea comandă.

## 3. Completați contactul, dacă lipsesc date

Odoo refuză factura și arată datele care lipsesc. Mesajul poate apărea după ecranul **Valoare plătită**.

![Mesajul care arată că pe contact lipsește județul](images/ret_03_contact_incomplet.png)

- Completați contactul în aplicația **Contacte**.
- Deschideți returul din lista **Comenzi** a punctului de vânzare.
- Apăsați din nou **Validează**.

## 4. Scoateți numerarul din casa de marcat

Aplicați pasul doar la returul în numerar, cu factura automată.

Odoo trimite casei un fișier de scoatere a sumei, cu rândurile **Am primit** și **Semnatura:** în două exemplare. La returul cu cardul, Odoo nu trimite nimic la casă.

- Documentul scos de casă nu înlocuiește dispoziția de plată. Întocmiți dispoziția de plată din Odoo sau pe formular și cereți semnătura clientului pe ea.
- Respectați limitele de numerar din **Plafoane de numerar**. Restul se restituie fără numerar.

Cu registrul dispozițiilor de casă instalat, returul are și butonul **Dispoziție de casă**.

## 5. Verificați factura de retur

- Deschideți **Punct de vânzare → Comenzi → Comenzi** și comanda cu **RETUR** în nume.
- Apăsați butonul **Factură**.

![Comanda de retur cu butonul Factură și comanda returnată](images/ret_04_comanda_retur.png)

Factura de retur arată bonul inițial și numărul lui fiscal, dacă Odoo îl are.

![Nota de credit client cu linia returnată și referința la bonul inițial](images/ret_05_factura_retur.png)

## 6. Emiteți facturile rămase

Acest pas este pentru contabil, la retururile făcute fără factură.

- În lista **Comenzi**, alegeți filtrul **Retururi fără factură**.

![Filtrul Retururi fără factură aplicat pe lista de comenzi](images/ret_06_filtru.png)

- Verificați că fiecare comandă are client.
- Selectați comenzile cu starea **Postat** sau **Plătit**, nu cele anulate.
- Apăsați **Acțiuni → Emite facturile de retur**.

![Meniul Acțiuni cu opțiunea Emite facturile de retur](images/ret_07_actiune.png)

- Reîncărcați lista și verificați factura pe fiecare comandă.

**Atenție:** factura emisă ulterior primește data de azi, nu data returului. Emiteți-o cât mai repede și treceți pe ea data returului.

## 7. Păstrați documentele returului

La fiecare retur păstrați nota de recepție și constatare de diferențe, dispoziția de plată și factura de retur.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Restul dat clientului la o vânzare | Nu este retur și nu cere factură de retur. |
| Returul și comparația cu raportul Z | Retururile nu se emit pe casă. Vedeți [Închiderea casei: raportul Z în Odoo](inchidere-casa-raport-z.md). |
| Renunțați la un retur refuzat | Ștergeți comanda din lista **Comenzi** și refaceți returul. |

## Articole conexe

- [Bon fiscal din punctul de vânzare](bon-pos.md)
- [Închiderea casei și raportul Z](inchidere-casa.md)
