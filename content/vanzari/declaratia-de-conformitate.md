# Declarația de conformitate pe lot, livrare și factură

Mulți clienți cer, odată cu marfa, o declarație că produsele respectă standardele și specificațiile producătorului. Odoo tipărește această declarație din lot, din livrare sau din factură, cu număr și dată.

Articolul este pentru responsabilul de calitate, gestionar și operatorul de facturare.

La prima tipărire, Odoo creează declarația și îi dă un număr de forma DC/00001. La tipăririle următoare, Odoo folosește din nou aceeași declarație.

:::{important}
Textul declarației este fix. Această declarație nu înlocuiește declarația UE de conformitate pentru produsele cu marcaj CE. Dacă un client cere alt formular, aveți nevoie de un raport separat.
:::

## Înainte de a începe

Configurarea se face o singură dată. Aveți nevoie de:

- adresa și CUI-ul companiei, completate, deoarece apar pe declarație;
- numărul de la Registrul Comerțului, care apare dacă este completat în localizarea românească;
- dreptul de utilizator în **Vânzări**, pentru meniul declarațiilor, și în **Inventar**, pentru loturi și livrări.

Dacă firma are un cod de formular în sistemul de management al calității, administratorul îl completează o singură dată:

- Deschideți **Setări → Utilizatori și companii → Companii** și deschideți compania.
- Completați **Cod formular declarație de conformitate**, de exemplu „FC-01”. Salvați.

Codul apare la finalul declarației, după semnătură. Dacă lăsați câmpul gol, nu apare nimic.

![Formularul companiei, cu câmpul Cod formular declarație de conformitate completat](images/dcf_10_companie_cod_formular.png)

Dacă lucrați cu loturi:

- Deschideți **Inventar → Configurare → Setări** și bifați **Loturi & Numere seriale**. Salvați.
- Pe fiecare produs urmărit pe loturi, deschideți pagina **Inventar**.
- Dacă declarația trebuie să arate data expirării, bifați **Data expirării**.

## 1. Completați referințele de calitate pe produs

**Cine face pasul:** responsabilul de calitate.

- Deschideți **Vânzări → Produse → Produse** și deschideți produsul.
- Deschideți pagina **Control calitate**.
- Completați **Standardul de firmă**, **Fișa tehnică**, **Specificație tehnică** și **Standarde**.

**Fișa tehnică** și **Specificație tehnică** sunt texte, de exemplu „FT-14/2025”. În **Standarde** scrieți standardele aplicabile și, dacă este nevoie, condițiile de păstrare.

Declarația tipărește doar referințele completate.

![Pagina Control calitate a unui produs, cu standardul de firmă, fișa tehnică, specificația tehnică și standardele completate](images/dcf_01_produs_control_calitate.png)

## 2. Completați data producerii pe lot

**Cine face pasul:** responsabilul de calitate sau gestionarul.

- Deschideți **Inventar → Produse → Loturi / Numere seriale** și deschideți lotul.
- În secțiunea **Informații**, completați **Data producere**. Salvați.

Data producerii devine data declarației lotului. La loturile cu dată de expirare, ea este și data planului de control al calității. **Data producere** nu modifică data expirării.

:::{important}
Completați data înainte de prima tipărire. Declarația păstrează data pe care o are la creare. Dacă ștergeți data, Odoo pune la loc data creării lotului.
:::

![Formularul unui lot, cu câmpul Data producere în secțiunea Informații](images/dcf_02_lot_data_producere.png)

## 3. Tipăriți declarația din lot

**Cine face pasul:** gestionarul sau responsabilul de calitate.

- În formularul lotului, apăsați meniul **⋮**.
- Selectați **Tipăriți → Declarație de conformitate**.

Odoo creează declarația lotului, dacă nu există, și generează PDF-ul. Dacă lotul nu are dată de producere, declarația primește data zilei.

Înainte de a trimite documentul, verificați:

1. compania care emite declarația: nume, CUI, număr de registru și adresă;
2. numele produsului, numărul lotului și data expirării, dacă lotul are expirare;
3. lista de sub „este realizat în conformitate cu”;
4. data planului de control al calității;
5. codul formularului, dacă este completat pe companie.

![Declarația de conformitate DC/00001 pentru o vopsea lavabilă, cu lotul, data expirării, standardele și rândul de semnătură](images/dcf_03_declaratie_din_lot.png)

Odoo nu tipărește semnătura. Semnați documentul după tipărire. Capturile arată o companie demonstrativă fără CUI și număr de registru.

## 4. Tipăriți declarațiile din livrare

**Cine face pasul:** gestionarul.

Declarațiile se tipăresc doar pentru livrările către clienți. Pe o recepție, un retur sau un transfer intern, Odoo afișează un mesaj și nu creează declarații. Regula este aceeași pentru formularul 2.

- Deschideți **Inventar → Operații → Transferuri → Livrări** și deschideți livrarea.
- Apăsați meniul **⋮** și selectați **Tipăriți**.
- Selectați **Declarație de conformitate**.

![Livrare în starea Efectuat, cu meniul Tipăriți și cele două declarații de conformitate](images/dcf_04_livrare_meniu_tiparire.png)

Odoo tipărește câte o declarație pentru fiecare lot livrat. Pentru fiecare produs fără lot tipărește o declarație pe produs, cu data efectivă a livrării. Serviciile nu primesc declarație.

Verificați că apar toate loturile și toate produsele fără lot din livrare. Pentru pașii de livrare, vedeți articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

![Două declarații de conformitate tipărite dintr-o livrare: una pentru un produs cu lot și una pentru un produs fără lot](images/dcf_05_declaratie_din_livrare.png)

## 5. Tipăriți declarația pe livrare (formularul 2)

**Cine face pasul:** gestionarul.

Folosiți acest formular dacă clientul vrea un singur document pentru toată livrarea. El conține un angajament privind siguranța consumatorilor, siguranța alimentelor și condițiile de păstrare.

- În livrare, apăsați meniul **⋮** și selectați **Tipăriți**.
- Selectați **Declarație de conformitate 2**.

Folosiți formularul doar pentru produsele la care firma poate susține acest angajament. Responsabilul de calitate aprobă folosirea lui.

:::{important}
Nu folosiți formularul la produsele cu dată limită de consum. Păstrați o copie a documentului semnat.
:::

Documentul arată compania, punctul de lucru al depozitului, comanda clientului și un tabel cu produsele. Coloana **Condiții de păstrare și transport** preia textul din **Standarde** de pe produs.

Coloana **Data expirării** arată data din câmpul **Expirare** al lotului.

La comandă apare referința clientului, deci completați **Referință Client** în comandă. Formularul 2 nu are număr sau cod de formular și nu apare în lista declarațiilor.

![Declarația de conformitate 2, cu tabelul produselor, cantitățile, loturile și condițiile de păstrare](images/dcf_06_declaratie_formular_2.png)

## 6. Tipăriți declarațiile din factură

**Cine face pasul:** operatorul de facturare.

- Deschideți **Facturare → Clienți → Facturi** și deschideți factura client postată.
- Apăsați meniul **⋮** și selectați **Tipăriți → Declarație de conformitate**.

Raportul funcționează pentru facturile de client și chitanțele de vânzare postate. Pe o factură de furnizor, o notă de credit sau o factură în ciornă ori anulată, Odoo afișează un mesaj și nu creează declarații.

Odoo tipărește o declarație pentru fiecare lot livrat pe comanda facturată. Celelalte produse primesc o declarație pe produs, cu data facturii. Serviciile, secțiunile, notele și liniile fără produs sunt ignorate.

Un lot folosește mereu aceeași declarație. Un produs fără lot o folosește din nou doar dacă data facturii este data livrării. Altfel, Odoo creează o declarație cu alt număr, deci comparați numerele cu cele din livrare.

Pentru facturare, vedeți articolul [Facturarea din livrări și loturi](facturare-din-livrari.md).

## 7. Găsiți și corectați declarațiile

**Cine face pasul:** responsabilul de calitate.

- Deschideți **Vânzări → Produse → Declarație de conformitate**.

Lista arată **Număr**, **Data Declarație**, **Produs**, **Lot** și referințele de calitate.

![Lista declarațiilor de conformitate, cu număr, dată, produs și lot](images/dcf_08_lista_declaratii.png)

Declarațiile create anterior din recepții sau din facturi de furnizor rămân în listă. Verificați-le și decideți ce faceți cu ele.

În formularul unei declarații puteți corecta **Produs**, **Lot** și **Data Declarație**. Referințele de calitate doar se afișează. Le modificați pe produs.

:::{important}
O declarație retipărită arată referințele actuale ale produsului și codul actual al companiei, nu cele de la prima tipărire.
:::

Pentru a retipări, apăsați meniul **⋮** și selectați **Tipăriți → Declarație de conformitate**.

![Formularul declarației DC/00001, cu produsul, lotul, data și referințele de calitate](images/dcf_09_declaratie_formular.png)

Pentru o declarație pe care o faceți fără tipărire, apăsați **Nou(ă)** în listă. Introduceți numărul manual, deoarece Odoo numerotează doar declarațiile create la tipărire.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Data declarației este veche după ce ați schimbat **Data producere** | Corectați **Data Declarație** în formularul declarației. |
| Mesajul „Declarația de conformitate se emite doar pentru facturile de client postate. ...” | Tipăriți din factura de client postată. |
| Mesajul „Declarația de conformitate se emite doar pentru livrările către clienți. ...” | Tipăriți din livrarea către client. |
| O referință de calitate nu apare pe declarație | Completați pagina **Control calitate** a produsului. |
| Livrarea nu este încă validată | Validați livrarea înainte de tipărire. Altfel, produsul fără lot primește data zilei. |
| Lucrați cu mai multe companii | Declarația se emite de compania documentului. Un lot comun primește o declarație în fiecare companie care îl tipărește. |
| Selectați în listă mai multe transferuri | Odoo tipărește declarațiile doar pentru livrările din selecție. |
| Declarația în română sau în engleză | Textul de răspundere are alt conținut în fiecare limbă. Cele două variante nu sunt echivalente. Responsabilul de calitate aprobă textul înainte de trimitere. |
| La finalul declarației apare un cod pe care firma nu îl folosește | Cereți administratorului să corecteze sau să șteargă codul de pe companie. |
| Formularul 2 arată „Registration Nr.” | Rubrica este în engleză și rămâne goală. |

Declarația nu generează note contabile.
