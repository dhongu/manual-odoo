# Plata salariilor în extrasele bancare

Extrasul de cont conține câte o linie pentru fiecare salariu virat, cu numele angajatului și suma. După import, oricine are acces la bancă în Odoo ar putea citi aceste date.

Un model de reconciliere rezolvă ambele probleme: trece plățile pe contul 421 și înlocuiește detaliile personale cu un text general. Anonimizarea apare numai dacă funcția este instalată în baza dumneavoastră.

## Înainte de a începe

- Ați citit [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md) și [Modele de reconciliere](modele-de-reconciliere.md).
- Ați înregistrat [nota de salarii](import-note-salarii.md) a lunii, astfel încât contul 421 să aibă soldul de plată.
- Știți textul cu care banca marchează salariile în extras. El trebuie să fie același la fiecare plată.

## 1. Creați modelul pentru salarii

- Deschideți **Contabilitate → Tablou de bord**.
- Pe cardul băncii, apăsați ⋮. În grupul **Reconciliere**, selectați **Modele**, apoi apăsați **Nou(ă)**.
- În **Jurnale** ①, selectați banca din care plătiți salariile.
- În **Valoare** ②, selectați **Este mai mic sau egal cu** și lăsați 0, pentru ca modelul să se aplice numai plăților.
- În **Eticheta** ③, selectați **Potrivire Regex** și introduceți textul, de exemplu `^VIRARE SALARIU`.
- Bifați **Anonimizează tranzacțiile potrivite** ④, pentru ca Odoo să înlocuiască detaliile personale.
- În **Etichetă anonimizată** ⑤, introduceți textul care rămâne vizibil, de exemplu **Plată salarii**.
- În **Elemente corespondente** ⑥, adăugați contul 421000, cu **Procentaj de sold** 100.

![Modelul Plată salarii, cu condițiile, anonimizarea și contul 421000](images/sle_01_model.png)

Semnul `^` cere ca descrierea să înceapă cu acest text. Dacă banca scrie altceva la început, folosiți **Conține**.

:::{warning}
Alegeți o condiție cât mai strictă. Anonimizarea șterge descrierea originală, deci o plată prinsă din greșeală nu mai poate fi recunoscută în Odoo.
:::

## 2. Verificați ce tranzacții se potrivesc

- Deschideți tranzacțiile băncii în **Potrivire bancă**.
- Verificați că butonul cu numele modelului, **Plată salarii**, apare numai pe liniile de salarii.

![Tranzacțiile băncii înainte de aplicarea modelului, cu butonul Plată salarii pe cele două salarii](images/sle_02_inainte.png)

Avansurile, popririle, contribuțiile și impozitul au alte conturi, de exemplu 425, 427, 431 și 444. Creați modele separate pentru ele, dacă apar în extras cu un text diferit.

## 3. Activați modelul

- Deschideți modelul și apăsați **Automatizează** ⑦.

Odoo aplică imediat modelul pe tranzacțiile deschise care respectă condițiile, apoi la fiecare extras nou.

![Tranzacțiile de salarii după aplicarea modelului, cu descrierea Plată salarii](images/sle_03_dupa.png)

Plățile ① apar acum cu textul general, fără partener, și sunt reconciliate pe contul 421000. Suma rămâne vizibilă, deoarece face parte din extras.

## 4. Importați extrasele următoare

- În **Potrivire bancă**, apăsați **Încărcare** și selectați fișierul primit de la bancă.
- După import, verificați că salariile au fost reconciliate și anonimizate.

Păstrați extrasul original în arhiva contabilă, cu acces restricționat, deoarece textul anonimizat nu îl înlocuiește. Dacă fișierul original rămâne atașat la extras în Odoo, el păstrează numele angajaților. Discutați cu administratorul cine are acces la extrase.

## 5. Verificați soldul contului 421

- Deschideți [fișa contului](fisa-de-cont.md) 421000 pe luna plății.
- Comparați plățile cu salariile nete din statul lunii pentru care ați plătit.

După plată, datoria acelei luni trebuie să fie zero. O diferență înseamnă de regulă un salariu neplătit sau o tranzacție pusă pe alt cont. La sfârșitul lunii, în sold rămân de obicei salariile lunii curente, care se plătesc luna următoare.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Banca trimite o singură linie pentru toate salariile. | Extrasul nu arată angajații. Folosiți modelul fără anonimizare. |
| O plată a fost anonimizată din greșeală. | Anulați reconcilierea și identificați plata în extrasul original al băncii. Corectați apoi condiția modelului. |
| Un salariu a fost returnat de bancă. | Încasarea nu respectă condiția de sumă. Reconciliați-o manual pe 421. |
| Salariul s-a virat unui angajat care este și furnizor. | Modelul folosește numai textul din extras. Separați plățile prin descrieri diferite. |
| Doriți să vedeți salariile pe angajat. | Folosiți statul de plată. Extrasul anonimizat nu mai are această informație. |

## Articole conexe

- [Modele de reconciliere](modele-de-reconciliere.md)
- [Import note de salarii](import-note-salarii.md)

**Proces:** CB035
