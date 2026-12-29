# Dispoziția de plată sau de încasare către casierie

Dispoziția de casă (cod 14-4-4) dispune casieriei o plată sau o încasare. La plățile fără alt document, este și document justificativ pentru registrul de casă. Întocmiți dispoziția când nu există alt document care dispune operațiunea, de exemplu la un avans de trezorerie sau la restituirea banilor pentru o marfă returnată cu bon fiscal.

Folosiți dispoziția de încasare pentru sume care nu sunt venituri din vânzări, de exemplu un avans nefolosit.

**Atenție:** dispoziția nu generează notă contabilă și nu verifică plafoanele de numerar. Verificați plafonul înainte de plată. Nota contabilă se înregistrează separat, la plata sau la încasarea din casă.

## Înainte de a începe

- Verificați că există un jurnal de tip **Numerar** pentru casierie.
- Pregătiți actul de identitate al beneficiarului și documentul sursă, de exemplu bonul fiscal al mărfii returnate.

## 1. Creați dispoziția

- În aplicația **Contabilitate**, deschideți meniul **Contabilitate → Dispoziții de casă**.
- Apăsați **Nou(ă)**.

## 2. Completați dispoziția

- În câmpul **Operațiune**, selectați **Dispoziție de plată** sau **Dispoziție de încasare**.
- Verificați câmpul **Dată** și selectați jurnalul casei în câmpul **Casierie**.
- Selectați persoana în câmpul **Beneficiar** și completați câmpul **Act de identitate**.
- Completați câmpul **Sumă**.
- În câmpul **Pentru**, completați motivul, apoi completați **Document sursă**.

Odoo păstrează actul de identitate doar pe dispoziție, nu și în fișa beneficiarului.

## 3. Emiteți și tipăriți dispoziția

- Verificați datele, deoarece după emitere câmpurile nu se mai pot modifica.
- Apăsați **Tipărește**.

Odoo emite dispoziția și generează documentul tipărit, deci nu este nevoie să apăsați întâi **Confirmă**. Dispoziția trece în starea **Emisă** și primește numărul, de exemplu DPCSH1/2026/00001. Numerotarea este separată pe casierie și pe operațiune și reîncepe în fiecare an.

![Dispoziția de plată către casierie în starea Emisă, cu numărul generat](images/cb_08_dispozitie_plata.png)

- Verificați că suma în litere este egală cu suma în cifre, apoi predați dispoziția casierului.

Documentul tipărit conține datele companiei, casieria, data, numărul, beneficiarul cu actul de identitate, suma în cifre și în litere, motivul și documentul sursă.

![Dispoziția de plată tipărită, cu suma în cifre și în litere](images/cb_09_dispozitie_plata_pdf.png)

Dacă dispoziția este deja emisă, tipăriți-o din meniul cu rotița de lângă număr, opțiunea **Dispoziție de casă (14-4-4)**.

## 4. Înregistrați plata sau încasarea

Înregistrați separat mișcarea de numerar în registrul de casă și scrieți pe ea numărul dispoziției.

**Atenție:** plata din casă poate primi și ea un număr DP, iar încasarea un număr DI. Documentul justificativ este dispoziția tipărită și semnată. Nu tipăriți o a doua dispoziție pentru aceeași sumă.

Nota contabilă depinde de situație:

| Situație | Nota contabilă |
|---|---|
| Retur pe bon fiscal | stornarea venitului și a TVA, cu ieșirea banilor din casă (707 și 4427 = 5311), și reintrarea mărfii în stoc |
| Retur cu factură de stornare | factura de stornare, apoi restituirea sumei către client (4111 = 5311) |
| Avans de trezorerie | acordarea avansului din casă (542 = 5311) |

La retur, TVA se stornează cu cota de la vânzarea inițială.

## Dosarul de retur

La returul pe bon fiscal, păstrați împreună:

- nota de recepție și constatare de diferențe, întocmită pe baza bonului;
- dispoziția de plată semnată.

Normele cer în dosar și factura. Stabiliți cu contabilul cum o emiteți când vânzarea s-a făcut doar pe bon fiscal.

## Cazuri speciale

- Pentru a anula o dispoziție, apăsați **Anulează**.
- Dacă dispoziția este greșită, anulați-o, păstrați-o și creați una nouă. Nu corectați o dispoziție emisă.
- **Resetează la ciornă** păstrează numărul documentului, deci nu îl folosiți pentru corecturi.
- Dacă Odoo afișează mesajul „Dispoziția de casă … nu mai este ciornă”, dispoziția este deja emisă. Tipăriți-o din meniul cu rotița.
