# Termene de plată în rate și în zile lucrătoare

Termenul de plată calculează scadența facturii după condițiile convenite cu partenerul. El poate împărți factura în rate și poate ține cont de weekenduri și de sărbătorile legale.

## Înainte de a începe

- Aveți dreptul **Administrator** în aplicația **Contabilitate**.
- Condițiile de plată sunt stabilite prin contract sau prin comandă.
- Generarea ratelor și zilele lucrătoare sunt funcții suplimentare. Dacă butoanele lipsesc, discutați cu echipa de implementare.

## 1. Creați un termen de plată

- Deschideți **Contabilitate → Configurare → Facturare → Termene plată** și apăsați **Nou(ă)**.
- Scrieți o denumire ① clară, deoarece clientul o vede pe ofertă și pe factură.
- La **Datorat** ②, completați procentul sau suma fiecărei tranșe. Procentele trebuie să însumeze 100.
- La **După** ③, completați numărul de zile și momentul de la care se numără, de exemplu de la data facturii.
- Verificați scadențele din **Previzualizare** ④, unde Odoo calculează un exemplu pentru 1.000 de lei.

![Un termen de plată cu avans de 30% și restul în 60 de zile](images/term_01_formular.png)

## 2. Generați rate lunare

Când plata se face în mai multe rate egale, asistentul scrie liniile în locul dumneavoastră.

- Creați termenul doar cu denumirea, apoi apăsați **Generare rate**.
- La **Tip** ①, alegeți **Procent** dacă termenul se folosește la facturi cu valori diferite sau **Sumă fixă** pentru o sumă convenită.
- Completați ziua din lună ② în care este scadentă fiecare rată și numărul de rate ③.
- La **Avans** ④, scrieți procentul sau suma scadentă la data facturii. Este prima tranșă a facturii, nu un avans încasat înainte de livrare.
- Apăsați **Aplică** ⑤, iar liniile vechi ale termenului sunt înlocuite cu cele calculate de asistent.

![Asistentul de generare a ratelor, cu avans de 30% și trei rate pe data de 15](images/term_02_rate.png)

- Verificați sumele și datele ratelor ① înainte de a folosi termenul. Ultima rată preia diferența din rotunjiri.

![Termenul generat, cu avansul și cele trei rate lunare](images/term_03_rezultat.png)

Prima rată este scadentă în luna următoare facturii, iar coloana **Luni în plus** mută fiecare rată următoare cu încă o lună.

## 3. Numărați doar zilele lucrătoare

Unele contracte prevăd plata în zile lucrătoare, caz în care weekendurile și sărbătorile nu se numără.

- Pe linia termenului, alegeți **Zile lucrătoare** în coloana **Numărare** ①.
- Bifați **Mută pe următoarea zi lucrătoare** ② dacă scadența nu trebuie să cadă într-o zi liberă.
- Verificați rezultatul în previzualizare ③. În exemplu, 10 zile lucrătoare de la 1 ianuarie 2027 duc la 19 ianuarie.

![Un termen de 10 zile lucrătoare, cu scadența calculată în previzualizare](images/term_04_lucratoare.png)

Calculul ține cont de sărbătorile din lista companiei, pe care Odoo o poate completa singur pentru fiecare an.

- Deschideți **Concediu → Configurare → Sărbători ale companiei** și apăsați **Încarcă sărbătorile legale**.
- Alegeți anul și comparați datele propuse cu zilele libere legale. Denumirile apar în engleză.
- Apăsați **Adaugă sărbătorile legale**, pentru ca termenele calculate de acum înainte să le sară.

![Fereastra Încarcă sărbătorile legale, cu zilele propuse pentru anul ales](images/term_06_sarbatori.png)

Repetați încărcarea pentru anul următor înainte de sfârșitul anului, astfel încât facturile din decembrie să aibă scadența corectă.

## 4. Folosiți termenul pe parteneri și pe documente

- Alegeți termenul pe fișa clientului, pagina **Vânzări & Achiziții**, pentru ca Odoo să îl propună pe documentele noi.
- Pe o factură în ciornă, alegeți termenul la **Termeni de plată** ① și verificați data facturii ②.
- Apăsați **Rate** ③ pentru a vedea fiecare scadență cu suma ei.

![Factura cu termenul de plată, data facturii și butonul Rate](images/term_05_factura.png)

Scadențele se calculează de la data facturii, iar facturile deja confirmate și le păstrează chiar dacă modificați termenul ulterior.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ziua ratei este 29, 30 sau 31 | În lunile mai scurte, rata este scadentă în ultima zi a lunii. |
| Termenul depășește 60 de zile | Odoo afișează un avertisment la termenele lungi în zile lucrătoare. Între firme, legea limitează astfel de termene, deci verificați cu contabilul dacă sunt permise. |
| Termenul de plată nu se poate schimba pe client sau pe factură | Firma folosește restricția termenelor. Administratorul acordă dreptul **Poate modifica termenele de plată**. |
| Clientul plătește mai puțin decât o rată | Încasarea stinge ratele în ordinea scadenței, iar restul rămâne de încasat. |
| Oferiți reducere la plata anticipată | Bifați **Discount anticipat** pe termen. Înainte de prima factură, contabilul verifică în setări conturile discountului și stabilește corecția de TVA. |

## Articole conexe

- [Urmărire plăți facturi scadente](urmarire-plati-facturi-scadente.md)
- [Date comerciale contact](../contacte/date-comerciale-contact.md)

**Proces:** PB007
