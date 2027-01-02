# Importul facturii de furnizor din XML

Când primiți factura ca fișier, nu mai tastați liniile pe comanda de achiziție. Odoo le citește din fișier, găsește produsele, completează comanda și creează factura furnizor. Pe parcurs actualizează și prețurile furnizorului.

XML-ul e-Factura conține datele facturii în format structurat, deci se citește exact. Pentru un furnizor din România, folosiți întotdeauna XML-ul. Pentru furnizorii care trimit numai PDF, vedeți [Importul facturii de furnizor cu AI](import-factura-ai.md).

Acest articol pornește de la un fișier aflat pe calculatorul dumneavoastră. Verificați că factura există și în SPV: o factură de la o firmă din România, netransmisă prin RO e-Factura, nu se înregistrează, iar amenda este egală cu TVA din factură. Păstrați XML-ul cu sigiliul electronic, nu doar datele importate.

Dacă factura a venit prin SPV, vedeți [Facturi din SPV și comanda de achiziție](../contabilitate/facturi-furnizori-spv-comanda-de-achizitie.md) și [Importul facturii pe comanda de achiziție](../contabilitate/importul-facturii-pe-comanda-de-achizitie.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Furnizorul există în Odoo, cu CUI-ul completat.
- Pentru o potrivire sigură, prețurile de furnizor ale produselor au **Cod produs furnizor** completat.
- Dacă furnizorii facturează în altă unitate decât cea din stoc (de exemplu la duzină), activați **Unități de măsură și ambalaje** în **Achiziții → Configurare → Setări**. Altfel comanda nu arată unitatea liniei.
- Factura și comanda sunt în aceeași monedă. Prețurile nu se convertesc.

În exemplu, Mobila Nord Demo SRL trimite factura MN-2026-1542 din 15 decembrie 2026:

| Articol pe factură | Cantitate | Preț | Valoare | Cum îl cunoaște Odoo |
|---|---|---|---|---|
| Raft metalic cu 5 polițe | 10 bucăți | 120 lei | 1.200 lei | are codul furnizorului |
| Lampă de birou | 2 duzini | 360 lei | 720 lei | doar după nume |
| Suport monitor reglabil | 5 bucăți | 90 lei | 450 lei | produs nou |

Totalul este 2.370 lei fără TVA, 497,70 lei TVA și 2.867,70 lei cu TVA.

## 1. Creați comanda și alegeți fișierul

Dacă aveți deja o comandă pentru această factură, deschideți-o. Dacă nu, mergeți la **Achiziții → Comenzi → Cereri de ofertă**, apăsați **Nou(ă)**, alegeți **Furnizor** și salvați.

- Apăsați **Import factură** ①. Nu folosiți **Încarcă factură**, care nu completează comanda.

![Cererea de ofertă goală, cu butonul Import factură](images/ifx_01.png)

- Încărcați XML-ul în câmpul **Fișier factură** ① (dacă nu aveți importul din PDF, câmpul se numește **Fișier XML**). Un XML deja atașat comenzii este preluat singur.
- Apăsați **Previzualizare** ②.

Lăsați bifate **Actualizează prețurile furnizorului** și **Creează factură furnizor**. Bifați **Validează recepția din XML** numai dacă marfa a sosit întreagă. Pe o comandă goală, avertismentul galben despre diferența de total este normal.

![Fereastra Import factură cu fișierul ales](images/ifx_02.png)

## 2. Verificați potrivirea produselor

Fiecare linie a facturii are un rând. Culoarea și coloana **Tip potrivire** ② spun cât vă puteți baza pe produsul găsit.

| Culoare | Tip potrivire | Ce faceți |
|---|---|---|
| Verde | **După cod furnizor**, **După cod de bare** | Verificați cantitatea și prețul. |
| Galben | **După nume** | Verificați că este același articol. |
| Roșu | **Negăsit** | Alegeți un produs sau o acțiune. |
| Fără culoare | **Ales manual** | Ați ales dumneavoastră produsul. |

- Pe un rând roșu, alegeți în **Produs** un produs existent. Dacă articolul chiar este nou, alegeți în **Acțiune** ① varianta **Creează produs nou**. Varianta **Ignoră** lasă linia în afara comenzii.
- Apăsați **Importă** ③.

![Previzualizarea cu un rând verde, unul galben și unul roșu](images/ifx_03.png)

Banda de explicații de deasupra tabelului este în engleză; culorile sunt cele din tabelul de mai sus. Dacă o comandă are deja linii, Odoo caută produsele numai între acestea. Un articol în plus apare roșu chiar dacă există în catalog, deci alegeți-l în **Produs**.

## 3. Citiți rezultatul și confirmați comanda

Secțiunea **Rezultat** ① arată ce s-a făcut: produsele create, liniile adăugate și compararea totalurilor. Factura furnizor nu se creează cât timp comanda nu este confirmată.

![Rezultatul primului import](images/ifx_04.png)

- Apăsați **Deschide comanda de achiziție**, butonul ② din imaginea de mai sus.
- Pe comandă, verificați liniile, unitățile ② și totalul.
- Apăsați **Confirmă comanda** ①.

![Comanda completată din fișier](images/ifx_05.png)

O linie nouă păstrează unitatea de pe factură, aici 2 duzini. O linie care era deja pe comandă își păstrează unitatea ei, iar Odoo convertește cantitatea și prețul: 2 duzini la 360 lei devin 24 de bucăți la 30 de lei.

Produsul nou este stocabil, dar nu are categorie, cod intern sau cost. Completați-le înainte de recepție și de confirmarea facturii, pentru că de categorie depind conturile.

## 4. Recepționați marfa

- Pe comandă, apăsați **Primire**.
- Numărați marfa, corectați coloana **Cantitate** ② dacă este cazul și apăsați **Validează** ①.

Recepția lucrează în unitatea de stoc, deci cele 2 duzini apar ca 24 de bucăți.

![Recepția, cu lămpile în bucăți](images/ifx_06.png)

## 5. Creați factura furnizor

Reveniți pe comandă și repetați importul aceluiași fișier: **Import factură**, **Previzualizare**, **Importă**. Toate rândurile sunt acum verzi, iar factura preia din fișier numărul, data și scadența.

- Verificați rezultatul ① și apăsați **Vezi factura furnizor** ②.

![Rezultatul cu factura creată](images/ifx_07.png)

- Comparați **Referință factură** ①, **Data facturii** ②, liniile ③ și totalul cu documentul furnizorului.
- Verificați **Dată contabilă**: ea stabilește luna în care intră factura. Pentru o factură din luna trecută, Odoo propune ultima zi a acelei luni. TVA se deduce cel mai devreme în luna în care aveți factura, deci schimbați data dacă ați primit-o mai târziu. În exemplu, factura și marfa au sosit pe 2 ianuarie, așa că data contabilă este 2 ianuarie 2027. La un furnizor cu [TVA la încasare](../contabilitate/tva-incasare-achizitii.md), TVA se deduce la plată.
- Verificați conturile și taxele. Dacă țineți stocul permanent, pe liniile de marfă recepționată trebuie să fie 408, nu 607. Contul 607 direct pe factură, ca în exemplu, este corect numai la inventarul intermitent. Apoi apăsați **Confirmă** ④.

![Factura furnizor în ciornă](images/ifx_08.png)

## 6. Ce se memorează pentru data viitoare

Cu **Actualizează prețurile furnizorului** bifat, Odoo scrie pe produs, în lista de prețuri a furnizorului, **Cod produs furnizor**, prețul, moneda și unitatea. De aceea lampa, găsită prima dată după nume, este găsită a doua oară după cod.

Și o alegere greșită se memorează. Dacă ați importat un rând pe alt produs, corectați codul și prețul în produs, în fila **Achiziție**. Reducerile și prețurile pe trepte de cantitate nu se actualizează, deci verificați-le separat.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Trimiteți XML-ul printr-un mesaj, o notă sau un e-mail pe comandă. | **Atenție:** importul pornește singur, fără previzualizare. Produsele necunoscute se creează, iar pe o comandă confirmată se validează recepția completă și se creează factura, chiar dacă marfa nu a sosit. Dacă s-a întâmplat, faceți returul recepției, altfel stocul și nota 371 = 408 rămân fără marfă. Pentru a verifica întâi, alegeți fișierul direct în fereastra **Import factură**. |
| Apăsați **Încărcare** în lista de cereri de ofertă, cu un XML. | Odoo creează comanda direct, fără previzualizare, și produse noi pentru liniile necunoscute. Verificați nota de import din istoric. Mesajul despre o eroare la import poate apărea chiar când liniile s-au completat. |
| Comanda are activitatea **Import SPV necesită verificare**. | Citiți nota din istoric, rezolvați liniile sau totalul, apoi marcați activitatea ca efectuată. |
| Apare că unitatea nu este cunoscută sau compatibilă. | Cantitatea și prețul au rămas neconvertite. Corectați linia pe comandă. |
| Apare că diferă cota de TVA. | Verificați poziția fiscală a furnizorului și taxele comenzii înainte de a confirma factura. |
| Factura are altă cantitate decât recepția. | Verificați recepția. Dacă marfa primită diferă de cea facturată, anunțați furnizorul. |

## Articole conexe

- [Importul facturii de furnizor cu AI: PDF și potrivirea produselor](import-factura-ai.md)
- [Importul facturii pe comanda de achiziție](../contabilitate/importul-facturii-pe-comanda-de-achizitie.md)
- [Facturi din SPV și comanda de achiziție](../contabilitate/facturi-furnizori-spv-comanda-de-achizitie.md)
- [Achiziție integrală de produse stocabile](achizitie-integrala-produse-stocabile.md)
