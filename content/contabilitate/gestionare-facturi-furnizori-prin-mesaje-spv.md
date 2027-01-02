# Gestionare facturi furnizori prin Mesaje SPV

În [Mesaje SPV](mesaje-spv.md) vedeți facturile primite de la furnizori prin SPV. Pentru fiecare factură, legați mesajul de o factură din Odoo sau creați factura din mesaj.

## Înainte de a începe

- Conexiunea firmei cu SPV este configurată.
- Utilizatorul are drepturi de contabil și vede meniul **SPV**.
- Pentru produsele care intră în stoc, citiți întâi [Facturi din SPV și comanda de achiziție](facturi-furnizori-spv-comanda-de-achizitie.md).

Despre ecranul mesajelor citiți și [Mesaje SPV](mesaje-spv.md).

## 1. Deschideți lista de mesaje

- Deschideți **Contabilitate → Contabilitate → SPV → Mesaje SPV**.
- Dacă firma folosește vederea împărțită, apăsați pictograma listei, din dreapta sus.
- Verificați că filtrul **Facturi achiziție** este selectat. Vederea împărțită îl selectează singură.

![Lista mesajelor SPV filtrată după Facturi achiziție](images/fsp_01_lista_facturi_achizitie.png)

Ca să vedeți separat facturile cu bon, grupați lista după **Tip**. Acestea apar în grupul **Factură achiziție cu bon**. Înainte de a crea factura, verificați dacă bonul este deja înregistrat, de exemplu într-un decont.

![Mesajele grupate după Tip, cu grupul Factură achiziție cu bon](images/fsp_03_grupare_tip.png)

## 2. Descărcați mesajele

- Apăsați **Actualizare**, ca Odoo să aducă mesajele noi din SPV.
- Selectați filtrul **Ciornă** și selectați mesajele.
- Apăsați **Descarcă**.

![Două mesaje ciornă selectate, cu butonul Descarcă](images/fsp_02_descarcare.png)

Odoo citește din fișierul primit referința, datele, sumele și denumirea furnizorului. Mesajul trece în starea **Descărcat**.

Dacă furnizorul nu există în Odoo, mesajul arată doar denumirea lui. Odoo creează contactul abia când creați factura.

În formularul complet, butoanele **ZIP** și **XML** descarcă fișierele primite. **PDF** descarcă factura atașată de furnizor, dacă există. **PDF ANAF** cere la ANAF un PDF generat din XML.

Dacă firma folosește vederea împărțită, un clic pe mesaj deschide panoul din dreapta. Panoul nu are butonul **Găsește factură**, deci deschideți formularul complet.

- Apăsați pictograma **Deschide formularul complet**, de deasupra panoului.

![Panoul mesajului, cu butoanele și factura citită din XML](images/fsp_15_panou.png)

## 3. Legați o factură care există deja

Folosiți acest pas dacă factura furnizorului este deja în Odoo.

- Deschideți mesajul și apăsați **Găsește factură**.

Odoo caută factura aceluiași furnizor cu **Referință factură** egală cu numărul din mesaj. Câmpul **Factură** se completează. Starea este **Factură** pentru o ciornă și **Efectuat** pentru o factură confirmată.

![Mesaj legat de o factură ciornă, în starea Factură](images/fsp_04_gaseste_factura.png)

Puteți selecta și mai multe mesaje în listă, apoi apăsați **Găsește factură**.

## 4. Verificați diferențele de sumă

Dacă totalul din mesaj diferă de totalul facturii legate, Odoo afișează totalul cu roșu. Comparația se face la **Găsește factură**.

![Lista cu un total afișat cu roșu](images/fsp_05_total_rosu.png)

- Deschideți factura din butonul **Factură** de pe mesaj.
- Comparați liniile cu factura furnizorului și corectați cantitatea, prețul sau taxa greșită.
- Verificați și contul liniei.
- Dacă diferă doar TVA-ul, cu câțiva bani din rotunjiri, apăsați creionul din dreptul TVA-ului. Introduceți TVA-ul din factura furnizorului.
- Pentru o diferență mai mare, verificați taxa și prețurile. Dacă factura furnizorului este greșită, cereți-i corectarea.
- Reveniți la mesaj și apăsați din nou **Găsește factură**.

![Factura ciornă cu un preț greșit și creionul din dreptul TVA-ului](images/fsp_06_factura_diferenta.png)

## 5. Creați factura din mesaj

Folosiți acest pas pentru servicii și pentru alte cheltuieli care nu intră în stoc.

- Deschideți mesajul și apăsați **Creează factură**. În panou, butonul este **Creează factura**.

Odoo creează o factură furnizor ciornă cu liniile din XML și atașează fișierul. În dreapta facturii apare o previzualizare PDF, generată din XML dacă furnizorul nu a pus un PDF. Previzualizarea nu este factura originală. Dacă furnizorul lipsește, Odoo creează contactul cu datele din XML. Dacă factura există deja, Odoo leagă mesajul de ea și nu creează alta.

## 6. Verificați liniile facturii

- Apăsați butonul **Factură** de pe mesaj.
- Verificați pe fiecare linie produsul, coloana **Cont** și coloana **Taxe**.
- Verificați câmpul **Dată contabilă**. Odoo propune ziua în care creați factura, nu data facturii.
- Dacă factura este dintr-o lună anterioară, întrebați contabilul ce dată folosiți.
- Dacă furnizorul aplică TVA la încasare sau taxare inversă, întrebați contabilul ce taxă selectați.

![Factura creată din mesaj, cu contul și taxa propuse de Odoo](images/fsp_07_factura_creata.png)

:::{important}
Odoo poate propune pentru un serviciu contul de cheltuieli cu mărfurile, **607000**, și o taxă pentru bunuri. În exemplu, un serviciu de curățenie, schimbați contul în **628000** și taxa în **21% S**. Alte servicii au alt cont, de exemplu chiria, transportul sau reparațiile.
:::

La sfârșitul lunii, cheltuiala aparține lunii în care s-a prestat serviciul. TVA-ul se deduce cel mai devreme în perioada în care aveți factura. Dacă cele două luni diferă, anunțați contabilul.

Odoo caută produsul de pe linie după codul furnizorului, codul de bare, codul intern și denumire. Dacă nu îl găsește, linia rămâne fără produs. Pe o linie cu produs, contul vine din categoria produsului.

## 7. Confirmați factura

- Apăsați **Confirmă**.

![Factura furnizor confirmată, cu contul de servicii](images/fsp_08_factura_confirmata.png)

## 8. Închideți mesajul

Dacă mesajul era deja legat de factura ciornă, starea lui nu se schimbă singură la confirmare.

- Deschideți mesajul și apăsați **Găsește factură**.

Mesajul trece în starea **Efectuat**.

![Mesaj în starea Efectuat](images/fsp_09_efectuat.png)

Dacă mesajul nu era legat, Odoo îl leagă singur la confirmare. Factura are în acest caz același număr și același furnizor.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul este în starea **Eroare**. | Citiți textul erorii de pe mesaj. Dacă fișierul nu este descărcat, apăsați din nou **Descarcă**. |
| Firma cere verificarea facturilor primite. | Apăsați **Acceptă** înainte de **Creează factură**. |
| Pe factura ciornă apare butonul **Digitizează documentul**. | Nu îl folosiți. Liniile vin deja din XML. |
| Factura este pentru produse care intră în stoc. | Citiți [Facturi din SPV și comanda de achiziție](facturi-furnizori-spv-comanda-de-achizitie.md). |

**Proces:** CB003
