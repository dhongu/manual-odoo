# Importul facturii de furnizor cu AI: PDF și potrivirea produselor

Unii furnizori, mai ales cei din străinătate, trimit factura numai în PDF. Odoo poate trimite documentul la un serviciu de inteligență artificială, care citește liniile și completează comanda de achiziție. Același serviciu poate propune și produsul potrivit pentru liniile pe care Odoo nu le recunoaște singur, atât la PDF, cât și la XML.

Rezultatul este o propunere, nu o certitudine: un serviciu de inteligență artificială poate citi greșit o cantitate sau poate alege un produs asemănător. La un furnizor din România, PDF-ul nu ține loc de e-Factura. Dacă furnizorul trimite XML, folosiți [importul din XML](import-factura.md), care citește datele exact. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Cunoașteți [importul facturii din XML](import-factura.md). Previzualizarea, confirmarea comenzii, recepția și factura sunt aceleași.
- Furnizorul există în Odoo, iar comanda este în moneda facturii.
- Firma a aprobat trimiterea documentelor la serviciul de inteligență artificială.

## 1. Activați funcțiile

Activați importul în **Achiziții → Configurare → Setări**, secțiunea **Facturare**, cu bifa **Import facturi PDF cu AI** ①. Aici stabiliți și limita zilnică de documente. Pentru potrivirea produselor, bifați **Potrivire produse cu AI** ②. Bifele se activează pe fiecare companie. Apăsați apoi **Salvează**.

![Cele două bife pentru inteligența artificială](images/ifx_09.png)

:::{important}
PDF-ul este trimis, împreună cu numele și CUI-ul firmei dumneavoastră, la un serviciu de inteligență artificială din afara bazei (Odoo AI sau furnizorul configurat de firmă). Verificați că aveți voie să trimiteți documentul.
:::

## 2. Importați factura din PDF

Pașii sunt aceiași ca la [importul din XML](import-factura.md), dar alegeți PDF-ul în **Fișier factură**. Un PDF nu se importă niciodată direct: se deschide întotdeauna previzualizarea. La un PDF cu mai multe pagini, așteptați citirea tuturor paginilor; pentru cele eșuate apăsați **Citește părțile rămase**.

Țineți PDF-ul alături și verificați, chiar dacă toate rândurile sunt verzi:

- numărul de rânduri, cantitățile și prețurile fără TVA;
- numărul, data, scadența și totalurile facturii;
- fiecare avertisment din banda galbenă. Un rând citit greșit, dar cu calculul corect, poate rămâne nesemnalat.

Dacă numai unele pagini sunt greșite, folosiți **Recitește paginile cu avertismente** sau alegeți **Pagini de recitit** și apăsați **Recitește**. O factură storno nu se importă; înregistrați-o manual.

## 3. Verificați potrivirea propusă de AI

Cu bifa **Potrivire produse cu AI**, Odoo cere inteligenței artificiale un produs numai pentru rândurile pe care nu le-a găsit singur. La serviciu pleacă numele și CUI-ul furnizorului, codul, descrierea, cantitatea și prețul rândului și o listă de produse candidate cu prețurile sau costurile lor.

- În previzualizare, propunerea apare pe un rând albastru, **Sugerat de AI**, cu **Încredere AI** și **Motivarea AI**. Verificați dimensiunea, modelul și ambalajul; schimbați produsul dacă nu corespunde.
- La importul automat din SPV, propunerile nu se aplică. Le găsiți în butonul **Sugestii AI** de pe comandă, unde apăsați **Validează** sau **Renunță**.

Un rând albastru importat sau o propunere validată se memorează, cu codul și descrierea furnizorului. Dacă nu apare nicio propunere, alegeți produsul manual.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apăsați **Încărcare** în lista de cereri de ofertă, cu un singur PDF. | Se deschide previzualizarea pentru o comandă nouă. |
| PDF-ul este o factură storno. | Nu se importă. Înregistrați-o manual. |
| Ați atins limita zilnică de documente. | Continuați a doua zi sau cereți administratorului să mărească limita. |
| O factură este deja creată din e-Factura. | Nu importați și PDF-ul aceleiași facturi. |

## Articole conexe

- [Importul facturii de furnizor din XML](import-factura.md)
- [Importul facturii pe comanda de achiziție](../contabilitate/importul-facturii-pe-comanda-de-achizitie.md)
