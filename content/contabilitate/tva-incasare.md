# TVA la încasare

În sistemul obișnuit, TVA devine exigibilă la livrare sau la prestare ori, dacă sunt mai devreme, la emiterea facturii sau la încasarea avansului. În sistemul TVA la încasare, TVA de pe vânzările dumneavoastră se datorează abia când clientul plătește. Pentru cumpărături, deducerea se amână până când plătiți dumneavoastră. Sistemul se aplică și la cumpărăturile de la un furnizor care îl folosește, chiar dacă firma dumneavoastră nu este înscrisă.

Între factură și plată, TVA stă în contul 4428 „TVA neexigibilă”: 442810 pentru vânzări și 442820 pentru achiziții. La fiecare încasare sau plată, Odoo face automat o notă care mută partea proporțională în 4427 (TVA colectată) sau în 4426 (TVA deductibilă). Aceste note sunt în jurnalul **Taxe pe bază de numerar**.

Dacă firma dumneavoastră poate aplica sistemul și de la ce dată stabiliți cu contabilul. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Firma folosește planul de conturi românesc.
- Știți dacă firma dumneavoastră este înscrisă în sistem și de la ce dată.
- Știți care furnizori aplică sistemul. Verificați Registrul ANAF la data emiterii facturii. Dacă furnizorul este înscris, dar a omis mențiunea „TVA la încasare”, deduceți tot la plată.
- Aveți drepturi de administrator în Contabilitate pentru configurare.

## Cine este la încasare

Contează regimul celui care emite factura, iar la achiziții și regimul firmei dumneavoastră. Regimul clientului nu schimbă nimic la vânzare.

| Firma dumneavoastră | Operațiunea | Rezultat |
|---|---|---|
| Obișnuită | Vânzare, oricare ar fi clientul | TVA obișnuit, pe 4427. |
| Obișnuită | Achiziție de la furnizor obișnuit | TVA obișnuit, pe 4426. |
| Obișnuită | Achiziție de la furnizor în sistem | TVA pe 442820, deductibil la plată. |
| În sistem | Vânzare cu locul livrării sau al prestării în România | TVA pe 442810, datorat la încasare. |
| În sistem | Orice achiziție internă | TVA pe 442820, deductibil la plată. |

Câteva operațiuni urmează regulile generale: cele scutite, taxarea inversă, regimurile speciale (agenții de turism, bunuri second-hand, aur de investiții), operațiunile cu locul în afara României și livrările către persoane afiliate. Afilierea se verifică la emiterea facturii, iar Odoo nu o recunoaște singur. Pe factura către o persoană afiliată, alegeți în **Poziție fiscală** valoarea **Regimul național (TVA)**, apoi apăsați **Actualizează taxele și conturile**.

## 1. Configurați compania

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Taxe**.
- Dacă firma este în sistem, bifați **Compania aplică TVA la încasare** ①. Pentru o firmă obișnuită, lăsați bifa goală.
- Verificați **Baza de numerar** și **Jurnalul bazei de numerar a taxei** ②.
- Citiți **Configurare TVA la încasare (RO)** ③. Dacă lipsește ceva, apăsați **Completează configurarea** ④. Butonul completează numai câmpurile goale.
- Apăsați **Salvează**. Verificarea citește valorile salvate.

![Setările de TVA la încasare: bifa firmei, jurnalul și verificarea](images/tvi_01.png)

Avertismentul galben despre taxele nemapate arată ce taxe nu au echivalent la încasare, de exemplu taxele de import sau cele cu deducere zero. Pe factură, acestea rămân exigibile la emitere. Verificați cu contabilul dacă lista conține o taxă pe care o folosiți pe operațiuni care trebuie să fie la încasare.

Câmpul **Cont tehnic pentru baza TVA la încasare** poate rămâne gol. Atunci baza impozabilă apare în notele de TVA pe contul de venituri sau cheltuieli din factură, cu aceeași sumă pe debit și pe credit. Alt cont se alege numai împreună cu contabilul și nu trebuie să fie din grupa 442.

Bifa nu are dată. Schimbați-o exact la data de la care se aplică regimul nou, după ce ați confirmat facturile în ciornă.

## 2. Verificați taxele

- Deschideți **Contabilitate → Configurare → Contabilitate → Taxe** și deschideți taxa de 21% cu descrierea „TVA la colectare - colectat 21%”.
- În fila **Opțiuni Avansate**, verificați **Exigibilitatea taxei** ①: **Pe baza plății**.
- Verificați **Cont de tranziție a bazei de numerar** ②: 442810 la vânzări, 442820 la achiziții.
- La taxele de vânzare, scrieți în **Etichetă în factură** ③ textul „TVA 21% la încasare” și salvați.

![Taxa la încasare: exigibilitatea, contul de tranziție și eticheta din factură](images/tvi_02.png)

Eticheta contează: ea se tipărește pe fiecare linie a facturii, iar factura emisă în sistem trebuie să poarte mențiunea „TVA la încasare”. Eticheta livrată cu planul de conturi este în engleză, „VAT collected 21%”, și nu conține mențiunea. Faceți la fel pentru fiecare cotă pe care o folosiți.

Nu trebuie să alegeți aceste taxe de mână. Poziția fiscală **Sistem de colectare TVA** înlocuiește taxele obișnuite cu cele la încasare. Odoo o pune singur pe documentele firmei înscrise și pe facturile de la furnizorii în sistem.

## 3. Verificați furnizorii în sistem

Dacă firma dumneavoastră este în sistem, nu aveți nimic de completat pe parteneri. O firmă obișnuită are nevoie de regimul fiecărui furnizor.

- Deschideți **Contabilitate → Furnizori → Furnizori** și furnizorul.
- În fila **Monitorizare ANAF**, apăsați **Sincronizează cu ANAF**.
- Verificați **Perioade TVA** ①: un rând **TVA la încasare (RTVAI)** și datele lui.

![Perioada de TVA la încasare a furnizorului](images/tvi_03.png)

Odoo alege regimul după **Data facturii**, adică data emiterii de către furnizor, nu data primirii. Dacă nu aveți sincronizarea cu ANAF, puneți de mână pe furnizor, în fila **Vânzări & Achiziții**, **Poziție fiscală** = **Sistem de colectare TVA**. O poziție pusă de mână are întâietate și nu se închide singură când furnizorul iese din sistem.

Nu puneți poziția **Sistem de colectare TVA** pe un client numai pentru că el este în sistem. La o firmă obișnuită, Odoo corectează factura de vânzare și scrie în istoric „TVA la încasare înlocuit cu TVA obișnuit: firma nu aplică sistemul TVA la încasare la vânzările ei.”

## 4. Emiteți factura de vânzare

Exemplul: firma este în sistem și facturează pe 10 noiembrie 2026 către Client Alfa Demo SRL servicii de 1.000 lei, plus TVA 21% de 210 lei.

- Creați factura ca de obicei și apăsați **Confirmă**.
- Deschideți fila **Elemente jurnal** și verificați că TVA este pe 442810 ①, nu pe 4427.
- După prima încasare apare butonul **Înregistrări pe bază de numerar** ②.

![Factura de vânzare cu TVA pe 442810](images/tvi_04.png)

Tipăriți factura și verificați că mențiunea „TVA la încasare” apare pe linii, în coloana **Taxe**. Dacă lipsește, corectați eticheta taxei, ca la pasul 2.

## 5. Încasați factura, parțial și total

- Importați sau introduceți extrasul de bancă și reconciliați linia cu factura. Vedeți [Reconcilieri și extrase](reconcilieri-extrase-standard-odoo.md).

Compensarea și cesiunea de creanță sunt tot încasări, deci TVA devine exigibilă și la ele.

Nota de TVA apare la reconcilierea banilor cu factura. Dacă jurnalul de bancă nu folosește un cont de plăți în așteptare, butonul **Plătește** trece factura doar în starea „În plată” și nu face nota de TVA. Ea apare când reconciliați linia din extras.

La prima încasare, de 605 lei pe 20 noiembrie, TVA exigibil este 605 × 21 / 121 = 105 lei, la o bază de 500 lei. Din butonul **Înregistrări pe bază de numerar** deschideți nota și verificați:

- TVA iese din 442810 ①;
- TVA intră în 4427 ②;
- baza de 500 lei apare pe ambele părți ale contului de venituri ③.

![Nota de TVA la încasarea parțială](images/tvi_05.png)

La încasarea restului de 605 lei, pe 10 decembrie, apare a doua notă. Lista arată câte o notă pentru fiecare încasare ①. Factura nu mai are sold în 442810.

![Cele două note de TVA ale facturii](images/tvi_06.png)

Fiecare notă intră în decontul de TVA al perioadei încasării, nu al facturii. Aici, 105 lei intră în noiembrie și 105 lei în decembrie.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura nu are nota de TVA după încasare. | Verificați că linia de extras este reconciliată cu factura și că taxa de pe factură este cea la încasare. |
| Factura de vânzare către un partener străin, cu TVA din România. | Odoo nu pune poziția. Alegeți **Sistem de colectare TVA**, apăsați **Actualizează taxele și conturile** și verificați 442810. |
| Aveți altă poziție pe partener, de exemplu taxare inversă. | Poziția rămâne. Vedeți [Taxare inversă](taxare-inversa.md). |
| Vindeți din magazin sau din comandă către un furnizor în sistem, iar firma dumneavoastră este obișnuită. | Factura se corectează singură. Pe bonul din magazin fără factură, alegeți **Regimul național (TVA)** înainte de plată. |

## Articole conexe

- [TVA la încasare: achiziții, ieșirea din sistem și verificare](tva-incasare-achizitii.md)
- [Jurnale de TVA: vânzări și cumpărări](jurnale-de-tva-vanzari-si-cumparari.md)
- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)

Continuați cu [achizițiile, ieșirea din sistem și verificarea](tva-incasare-achizitii.md).
