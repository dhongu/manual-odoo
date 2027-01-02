# Plata ramburs în magazinul online

La plata ramburs, clientul comandă pe site și plătește curierului când primește coletul. Firma are două riscuri: comenzile false sau uitate și coletele refuzate, pentru care plătește transportul în ambele sensuri.

De aceea comanda ramburs nu trebuie să intre direct în depozit. Odoo o poate ține ca ofertă până când clientul o confirmă dintr-un link primit prin e-mail sau până când un operator îl sună. Acest articol descrie configurarea, comanda clientului și confirmarea ei. Livrarea, factura, banii de la curier și refuzul coletului sunt în articolul [Plata ramburs: livrare și decontare cu curierul](plata-ramburs-decontare.md).

În exemplu, un client comandă 2 scaune de birou a câte 450,00 lei fără TVA și plătește livrarea de 25,00 lei fără TVA. Cu TVA 21%, totalul de plată la curier este 1.119,25 lei (1.089,00 lei scaunele și 30,25 lei livrarea).

Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Aplicațiile **Pagină web** și **eCommerce** sunt instalate, iar produsele sunt publicate. Vedeți [Adăugare și publicare produse](adaugare-si-publicare-produse.md).
- Serverul de e-mail de ieșire și acțiunile planificate funcționează. Fără ele, mesajul de confirmare nu pleacă.
- Configurarea cere drepturi de administrator. Confirmarea comenzilor cere dreptul de utilizator în Vânzări.

## 1. Activați metoda Plată ramburs

- Deschideți **Pagină web → Configurare → Comerț electronic → Plăți** și alegeți **Plată ramburs**.
- Dacă metoda nu apare în listă, căutați-o cu filtrul **Arhivat** și dezarhivați-o.
- Apăsați butonul de publicare din partea de sus, până arată **Publicat**.
- În fila **Restricții**, lăsați bifată **Confirmare manuală a comenzii** (①). Fără ea, Odoo confirmă comanda imediat ce clientul alege rambursul.
- Bifați **Confirmare de la client** (②), dacă vreți ca acesta să confirme singur prin link.
- Completați, la nevoie, **Cantitatea minimă** (③) și **Valoare maximă**. În Odoo în română, „Cantitatea minimă” este de fapt valoarea minimă a comenzii. La **Valoare maximă**, puneți cel mult 10.000 lei, plafonul zilnic de numerar de la o persoană fizică. De la o firmă, plafonul este de 5.000 lei.

**Reminder după (ore)** și **Activitate de apel după (ore)** au implicit 24 și 48. Valoarea 0 oprește pasul respectiv. Termenul activității trebuie să fie mai mare decât cel al reminderului.

![Fila Restricții a metodei Plată ramburs, cu Confirmare manuală a comenzii, Confirmare de la client și Cantitatea minimă](images/rbs_01_furnizor.png)

Jurnalul în care intră banii se configurează separat, în [articolul despre decontare](plata-ramburs-decontare.md#1-pregătiți-contul-și-jurnalul-rambursului).

## 2. Permiteți rambursul la livrare

- Deschideți **Pagină web → Configurare → Comerț electronic → Livrări** și alegeți metoda de livrare.
- Bifați **Plată ramburs** (①).

![Metoda de livrare Livrare standard, cu bifa Plată ramburs și prețul de 25,00 lei](images/rbs_02_livrare.png)

Odoo nu are o taxă separată de ramburs. Clientul plătește prețul metodei de livrare, iar comisionul curierului rămâne cheltuiala firmei.

Dacă unele produse nu se vând cu ramburs, deschideți categoria lor din **Pagină web → Comerț electronic → Produse → Categorii** și bifați **Fără numerar la livrare**. Contează categoriile alese pe produs, nu categoriile lor părinte.

## Când apare rambursul la client

Metoda **Plată ramburs** se afișează numai dacă sunt îndeplinite toate condițiile:

- metoda de livrare aleasă are bifa **Plată ramburs**;
- totalul comenzii este între **Cantitatea minimă** și **Valoare maximă** (0 înseamnă fără limită);
- nicio poziție din coș nu face parte dintr-o categorie **Fără numerar la livrare**;
- nu s-a generat deja un link de plată pentru comandă, ca banii să nu fie încasați de două ori;
- țara și moneda clientului respectă câmpurile **Țări** și **Monede** din fila **Restricții**.

Dacă nu rămâne nicio altă metodă de plată, clientul vede mesajul **Nu sunt disponibile metode de plată**.

## 3. Clientul plasează comanda

Drumul prin magazin este cel din [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md). La pasul de plată, clientul alege **Plată ramburs** (①) și apasă butonul de plată (②). Butonul poate apărea în engleză, **Confirm**.

![Pasul de plată, cu Plată ramburs selectată și butonul de plată](images/rbs_03_plata.png)

Pagina de mulțumire îi cere să confirme comanda și îi arată adresa de e-mail ascunsă parțial (①). Dacă mesajul nu ajunge, clientul poate apăsa **Retrimite e-mailul** de cel mult 3 ori.

![Pagina de mulțumire, cu mesajul Încă un pas: confirmați comanda](images/rbs_04_multumire.png)

## 4. Clientul confirmă sau anulează

Mesajul primit se numește **Confirmați comanda** și numărul ei. Conține suma de plată la livrare și butonul **Văd și confirm comanda**. Linkul este valabil 7 zile.

Linkul deschide o pagină cu produsele, totalul și adresa. Simpla deschidere nu schimbă nimic, deci un program care verifică linkurile din e-mail nu poate confirma comanda din greșeală.

- **Confirmă comanda** (①): oferta devine comandă de vânzare și Odoo creează livrarea.
- **Anulează comanda** (②): urmează întrebarea de siguranță; după **Da, anulează comanda**, oferta trece în starea **Anulat**.

![Pagina comenzii deschisă din link, cu butoanele Confirmă comanda și Anulează comanda](images/rbs_05_confirmare_client.png)

Dacă o limită de credit, o regulă de verificare sau o semnătură cerută oprește comanda, clientul vede că răspunsul lui a fost primit. Comanda rămâne ofertă, iar agentul primește o activitate cu motivul. Vedeți [Verificarea comenzilor](../vanzari/verificare-comenzi.md).

## 5. Operatorul urmărește comenzile în așteptare

- Deschideți **Vânzări → Comenzi → Oferte**.
- Urmăriți coloana **Confirmare ramburs** (①): **Așteaptă clientul**, **Confirmată**, **Anulată de client** sau **Închisă fără răspuns**.
- Pentru filtrare, folosiți **Ramburs: așteaptă clientul** și **Ramburs: anulate de client**. Scoateți filtrul **Ofertele mele** ca să vedeți și comenzile colegilor.

![Lista ofertelor, cu coloana Confirmare ramburs](images/rbs_07_lista.png)

După termenul de reminder, Odoo trimite un singur e-mail de reamintire. După termenul de apel, agentul primește o activitate de apel. Comanda nu se anulează singură.

Când sunați clientul, deschideți comanda:

- dacă este de acord, apăsați **Confirmată telefonic** (①);
- dacă nu a primit mesajul, corectați adresa de e-mail și apăsați **Retrimite confirmarea** (②); termenele pornesc din nou;
- dacă nu mai dorește comanda, apăsați **Anulează**.

![Oferta în așteptare, cu butoanele Confirmată telefonic și Retrimite confirmarea](images/rbs_06_oferta.png)

Dacă nu folosiți confirmarea de la client, comanda ramburs rămâne în starea **Ofertă trimisă**. Verificați telefonul și adresa, apoi apăsați **Confirmă** pe comandă. Butonul **Confirmă** funcționează și cât comanda așteaptă clientul: răspunsul se consideră închis fără răspuns.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Rambursul nu apare la plată. | Verificați pe rând condițiile de mai sus și dacă metoda este activă și publicată. |
| Comenzile ramburs se confirmă singure. | Bifați **Confirmare manuală a comenzii**. |
| Clientul nu are adresă de e-mail validă. | Odoo creează direct activitatea de apel. |
| Linkul arată **Linkul nu este valid**. | Linkul este incomplet sau mai vechi de 7 zile. Apăsați **Retrimite confirmarea**. |
| Comanda a fost anulată și apoi readusă la ofertă. | Apăsați **Retrimite confirmarea** pentru o cerere nouă. |
| Comanda vine din alt canal, de exemplu dintr-un marketplace sau este introdusă manual. | Nu primește cererea de confirmare. |

## Articole conexe

- [Plata ramburs: livrare și decontare cu curierul](plata-ramburs-decontare.md)
- [Comandă online în calitate de client](comanda-online-in-calitate-de-client.md)
- [Verificarea comenzilor](../vanzari/verificare-comenzi.md)
- [Generare AWB curieri](../vanzari/generare-awb-curieri.md)
