# Generare raport Intrastat

Declarația Intrastat raportează mișcările de bunuri între România și celelalte state din Uniunea Europeană. O depun lunar la Institutul Național de Statistică (INS) firmele care depășesc pragul anual, până pe 15 ale lunii următoare.

Odoo construiește declarația din facturile intracomunitare confirmate și produce fișierul XML. Fișierul îl încărcați dumneavoastră în aplicația INS. Funcțiile INS apar numai dacă sunt instalate și numai pentru o firmă din România. Intrastat nu face note contabile.

## Înainte de a începe

- Firma are completat codul de TVA. Fără el, butonul **XML** dă eroare.
- Utilizatorul care exportă are un număr de telefon pe contactul său.
- Partenerii intracomunitari au țara și codul de TVA completate.
- În **Contabilitate → Configurare → Setări** sunt completate codul implicit de tranzacție și modul de transport.

## 1. Pregătiți produsele

- Deschideți produsul și pagina **Contabilitate**, secțiunea **Intrastat**.
- Completați **Cod Marfă** (codul NC8), **Masă** (netă, în kg, fără ambalaj) și **Țara de Origine**.

![Secțiunea Intrastat de pe produs](images/ist_01_produs.png)

Codurile se găsesc în **Contabilitate → Configurare → Facturare → Cod Intrastat**.

Completați produsul **înainte** de facturare. Linia facturii preia țara de origine când este creată.

## 2. Completați termenii de livrare pe factură

- Pe factură, deschideți **Alte informații**.
- Completați **Incoterm**, înainte de confirmare.

![Câmpul Incoterm pe factură](images/ist_02_factura.png)

## 3. Deschideți raportul

- Mergeți la **Contabilitate → Raportare → Taxe și fiscalitate → Intrastat**.
- Alegeți luna raportată.
- Verificați modul: standard, sau **Mod extins** de la 10.000.000 lei pe an la sosiri ori 20.000.000 lei la expedieri.
- La **Raport** rămâne **Intrastat (Bunuri)**.

![Luna, modul și tipul raportului](images/ist_03_raport.png)

Liniile fără produs nu pot fi raportate. Odoo vă avertizează deasupra tabelului.

## 4. Verificați pragul

- Apăsați rotița de lângă titlu și alegeți **Intrastat Threshold**.

Fereastra arată, pe expedieri și pe sosiri, volumul anului, pragul, procentul și starea.

![Fereastra cu pragurile anuale](images/ist_04_prag.png)

Pentru 2026, pragul INS este de 1.000.000 lei la expedieri și 1.000.000 lei la sosiri. Odoo propune 900.000 lei la sosiri: corectați valoarea în setări.

Dacă un flux depășește pragul, îl declarați din acea lună până la sfârșitul anului următor. Volumul nu include produsele fără cod NC8, deci completați întâi codurile.

Pentru 2027, verificați pragurile și versiunea nomenclatorului NC8 pe intrastat.ro și actualizați setările în ianuarie.

## 5. Verificați erorile

- În filtrul modului și partenerilor, bifați o singură direcție, **Expediere** sau **Sosire**.
- Apăsați **Verificare INS**. Repetați pentru cealaltă direcție.

Odoo listează liniile cu date lipsă, de exemplu codul NC8 sau termenii de livrare. Verificarea este locală și nu trimite nimic la INS.

![Lista erorilor, cu o linie fără cod NC8](images/ist_05_verificare.png)

- Corectați datele și verificați din nou, până când lista este goală.

Verificați și coloana **Țara de origine** din raport. Valoarea **QV** arată o linie creată înainte de completarea produsului. Cereți sprijinul consultantului.

## 6. Generați fișierul XML

**Atenție:** alegeți o singură direcție **înainte** de export. Fără alegere, sosirile ajung în declarația de expedieri.

- În filtrul modului și partenerilor, bifați **Expediere** sau **Sosire**.
- Apăsați **XML**. Fișierul se descarcă pe calculator.

![Direcția Expediere aleasă și butonul XML](images/ist_06_xml.png)

Exportul nu verifică datele lipsă. Faceți întâi pasul 5.

## 7. Depuneți declarația

- Repetați exportul pentru cealaltă direcție, dacă o declarați.
- Încărcați fiecare fișier în aplicația INS, în termen.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați bifat și **Sosire**, și **Expediere**. | Exportul este refuzat. Lăsați o singură direcție. |
| Perioada are mai mult de o lună. | Alegeți o singură lună. |
| Apare **Ups!** la **XML**. | Completați codul de TVA al firmei. |
| Client persoană fizică, fără cod de TVA. | La expedieri se exportă ca partener neidentificat (QV). La o firmă, cereți codul de TVA. |
| Declarați un flux, dar luna nu are mișcări. | Depuneți o declarație nulă în aplicația INS, în același termen. |
| Ați găsit o greșeală după depunere. | Corectați și retransmiteți declarația ca revizuire. |
| Depuneți declarația extinsă. | Corectați valoarea statistică în aplicația INS: Odoo pune valoarea facturii. |
| Aveți retururi sau reduceri de preț. | Verificați liniile cu contabilul înainte de export. |
| Aplicația INS refuză versiunile de nomenclator. | Aliniați versiunile din setări cu cele din aplicația INS. |
| Vreți să comparați cu D390. | Apăsați **Reconciliere D390**, dacă apare. Verificați diferențele înainte de depunere. |
| Aveți și servicii intracomunitare. | Nu se declară în Intrastat. Apar în D390, după regulile de TVA. |

**Proces:** CB019
