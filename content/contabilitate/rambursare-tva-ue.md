# Rambursarea TVA plătite în alt stat UE (D318)

Când cumpărați motorină, cazare sau bilete la un târg în alt stat din Uniunea Europeană, furnizorul pune pe factură TVA din țara lui. Această TVA nu se deduce în decontul românesc. O puteți cere înapoi de la statul respectiv, prin declarația 318, depusă la ANAF. ANAF o trimite statului care face rambursarea.

Dreptul la rambursare urmează regulile statului în care ați cumpărat. Firma trebuie să fie înregistrată în scopuri de TVA în România și să aibă operațiuni cu drept de deducere.

În perioada cerută, firma nu trebuie să fi avut livrări sau prestări în statul respectiv, cu excepțiile legale (de exemplu, unele transporturi sau operațiuni cu taxare inversă). Dacă este înregistrată acolo în scopuri de TVA, verificați recuperarea prin decontul local.

Odoo adună facturile cu TVA străină, le grupează pe state și face câte un fișier pentru fiecare. Până la rambursare, TVA stă într-un cont de creanțe, separat de 4426. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Verificați că factura are TVA străină. Achizițiile intracomunitare cu taxare inversă nu intră aici: ele rămân în [D300](decontul-de-tva-d300-generare-verificare-si-depunere.md).
- Dacă furnizorul a pus TVA din greșeală, cereți-i o factură corectată. Rambursarea nu se acordă pentru TVA facturată incorect.
- Completați pe companie CUI-ul, adresa, e-mailul și un cont bancar cu IBAN și BIC.
- Activați monedele statelor în care cumpărați. Vedeți [Monede și cursuri](monede-si-cursuri.md).

## Termenul și sumele minime

- Cererea se depune până la 30 septembrie a anului următor.
- Perioada este de cel puțin 3 luni și de cel mult un an. Poate fi mai scurtă numai dacă este restul anului, de exemplu noiembrie și decembrie.
- Pentru un an întreg sau pentru restul anului, suma cerută unui stat este de cel puțin 50 EUR. Pentru o perioadă mai mică de un an, dar mai mare de 3 luni, este de cel puțin 400 EUR. Pentru o perioadă de exact 3 luni, verificați pragul cu statul care rambursează, înainte de depunere. În afara zonei euro se ia echivalentul în moneda statului.

**Odoo nu verifică aceste limite**, și nici validatorul ANAF instalat local. Fișierul se generează și pentru o sumă prea mică sau pentru o singură lună. Verificați-le separat pentru fiecare stat.

## 1. Pregătiți contul și taxele

- În **Contabilitate → Configurare → Contabilitate → Plan de Conturi**, creați un analitic al contului 461, de exemplu 461100 „TVA de recuperat din alte state UE”, cu tipul **Active Curente**. Contul 461000 din plan este de tip creanță și Odoo nu îl propune pe linia unei taxe.
- În **Contabilitate → Configurare → Contabilitate → Taxe**, creați câte o taxă pentru fiecare stat și cotă, de exemplu „TVA DE 19%”. La **Tipul Taxei** alegeți **Achiziții** ①.
- În **Definiție**, puneți contul 461100 ② pe linia taxei, la facturi și la rambursări. Lăsați goală coloana **Grile fiscale**, ca taxa să nu intre în D300.
- Din butonul de coloane al fiecărei liste, afișați **Închiderea intrării fiscale** și debifați-o la facturi ③ și la rambursări ④.

![Taxa TVA DE 19%, pe contul 461100, cu închiderea fiscală debifată](images/rue_01_taxa.png)

:::{warning}
**Nu săriți peste ultimul pas.** Cu bifa pusă, nota de închidere a TVA scoate TVA străină din 461 și micșorează cu ea TVA de plată în România. Debifați după ce ați ales contul, fiindcă Odoo pune din nou bifa la schimbarea lui.
:::

## 2. Alegeți codul de cheltuială

Declarația cere natura fiecărei cheltuieli, printr-un cod de la 1 la 10. Odoo îl ia de pe contul de cheltuieli.

- Deschideți contul din **Plan de Conturi** și alegeți **Cod cheltuială D318** ①.

![Contul 602200, cu codul 1 - Combustibil](images/rue_02_cont.png)

În exemplu, 602200 are codul **1 - Combustibil**, iar 625000 are codul **6 - Cazare**. Un cont fără cod intră la **10 - Altele**. Dacă pe același cont țineți cheltuieli de naturi diferite, faceți conturi analitice.

## 3. Înregistrați facturile

- Creați [factura de furnizor](facturi-avansuri-si-plati.md). Furnizorul ① are nevoie de țară, adresă și cod de TVA.
- Alegeți moneda statului care rambursează ②: EUR pentru Germania, HUF pentru Ungaria. Scrieți baza și TVA exact ca pe factură.
- Pe linie, înlocuiți taxa propusă cu taxa străină ③. Pentru un furnizor din UE, Odoo propune regimul intracomunitar.
- Scrieți numărul facturii în **Referință factură**. El ajunge în declarație.

![Factura de motorină de la Autohof Demo GmbH, de 500 EUR plus TVA 95 EUR](images/rue_03_factura.png)

După **Confirmă**, verificați fila **Elemente jurnal**. La un curs de 5 lei, TVA de 95 EUR este pe 461100 ①, cu 475 lei, iar cheltuiala rămâne fără TVA.

![Nota facturii: 2.500 lei în 602200 și 475 lei în 461100](images/rue_04_nota.png)

Pentru o corecție a furnizorului, apăsați **Notă credit** pe factura inițială. Așa documentele rămân legate și Odoo scade corecția din suma cerută.

## 4. Completați setările cererii

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Declarații ANAF România**.
- Alegeți **Limba cererii D318** ①. Verificați ce limbi acceptă statul respectiv.
- Alegeți **Tip titular cont D318** ② și **Cont bancar rambursare D318** ③. Fără un cont ales, Odoo îl folosește pe primul al companiei.
- Apăsați **Salvează**.

![Setările D318: limba, titularul și contul bancar](images/rue_05_setari.png)

## 5. Verificați raportul

- Deschideți **Contabilitate → Raportare → Rapoarte de extras → D318 - Rambursare TVA UE**.
- Alegeți perioada ①. Raportul se deschide pe anul curent, deci în ianuarie 2027 treceți la 2026.

![Raportul D318 pe 2026: Germania cu 104 EUR și Ungaria cu 27.000 HUF](images/rue_06_raport.png)

Fiecare stat are grupul și moneda lui. Germania ② are 104 EUR. Factura de motorină ③ apare cu 76 EUR, adică 95 EUR minus 19 EUR dintr-o notă de credit. Ungaria ④ are 27.000 HUF. Totalul general apare numai când toate statele au aceeași monedă.

Comparați fiecare linie cu factura. Apoi verificați suma în coloana **TVA deductibil**: ea este egală cu toată TVA de pe factură. Dacă aveți [pro-rata](deductibilitate-tva.md) sau dacă statul nu rambursează integral o cheltuială, suma cerută trebuie redusă înainte de depunere, iar Odoo nu face acest calcul.

Nu exportați cât timp există rânduri cu o explicație în paranteză:

- **notă de credit fără factura ei în această cerere** ①: dacă factura este într-o altă perioadă a anului, extindeți perioada. Dacă ați cerut-o deja, anunțați statul după procedura lui;
- **în EUR, se așteaptă HUF** ②: înregistrați factura în moneda statului. Până atunci, totalul grupului adună monede diferite și nu este corect.

![Rânduri de corectat: o notă de credit fără factură și o factură în altă monedă](images/rue_07_verificare.png)

## 6. Generați fișierul și depuneți

- Apăsați **D318 file XML (Soft J)** ⑤, din raportul de la pasul 5. Pentru mai multe state primiți o arhivă cu câte un fișier pentru fiecare.
- Verificați fiecare fișier cu DUKIntegrator, apoi depuneți-l. Vedeți [Depunerea declarațiilor](depunere-declaratii.md).
- Păstrați facturile. Statul care rambursează vă poate cere copii și informații suplimentare.

Notați ce perioadă ați cerut. Odoo nu marchează facturile trimise, deci o perioadă aleasă greșit le poate include din nou.

## 7. Înregistrați rezultatul

Statul german aprobă 100 EUR din 104, iar cursul din ziua încasării este 5,10 lei. Faceți înregistrările din extrasul de bancă și printr-o notă manuală:

| Operațiunea | Debit | Credit | Suma |
|---|---|---|---|
| Încasarea a 100 EUR, la cursul din factură | 5124 | 461 | 500 lei |
| Diferența favorabilă de curs | 5124 | 765 | 10 lei |
| Partea respinsă, 4 EUR | 625 | 461 | 20 lei |

Dacă banii intră într-un cont în lei, folosiți 5121. O diferență nefavorabilă merge în 665. Partea respinsă trece pe contul cheltuielii inițiale. După aceste note, în 461 rămâne numai TVA cerută Ungariei.

La sfârșitul fiecărei luni, creanța în valută intră în [reevaluarea valutară](reevaluare-valutara-lunara-omfp-1802-fara-stornare.md). Atunci diferența de la încasare se calculează față de ultimul curs de reevaluare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Factura nu apare în raport. | Verificați că este confirmată, că are TVA și că furnizorul are altă țară din UE decât România. Perioada se alege după **Data facturii**. |
| Apare în raport o factură care nu se rambursează. | Raportul ia orice factură cu TVA de la un furnizor din UE. Verificați taxa și dreptul la rambursare. |
| Nota de închidere a TVA a stins contul 461. | Debifați închiderea pe taxă. Dacă decontul nu este depus, resetați declarația lunii și validați-o din nou. |
| Exportul cere cont bancar sau e-mail. | Completați IBAN-ul și BIC-ul contului, respectiv e-mailul companiei. |
| Suma este sub limită. | Așteptați și cereți tot anul într-o singură cerere. Dacă nici anul nu ajunge la 50 EUR, treceți TVA pe cheltuială. |

## Articole conexe

- [Cererile de rambursare a TVA](rambursare-tva.md)
- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
- [Taxare inversă](taxare-inversa.md)
- [Reconcilieri și extrase](reconcilieri-extrase-standard-odoo.md)
