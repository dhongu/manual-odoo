# Fișa partenerului în valută

Fișa arată soldul fiecărui partener în lei și în moneda tranzacției, de exemplu EUR sau USD. O folosiți pentru verificare și pentru confirmarea soldurilor cu partenerii externi.

Fișa standard din Odoo arată în principal sumele în lei. Acest raport apare numai dacă funcția este instalată, pentru o companie din România.

## Înainte de a începe

- Facturile și plățile în valută sunt înregistrate.
- Valutele sunt active și au cursuri în **Valute**.

## 1. Deschideți raportul

- Deschideți **Contabilitate → Raportare → Rapoarte partener → Fișa Partenerului în Valută**.

Raportul pornește pe anul curent. Din butonul cu anul puteți selecta altă perioadă.

## 2. Alegeți tipurile de cont

- Deschideți filtrul **Cont: Parteneri comerciali**.
- Bifați sau debifați **Creanță**, **Creanțe non-comerciale**, **Datorie** și **Datorii non-comerciale**.

Implicit sunt bifate **Creanță** și **Datorie**, adică de regulă clienții și furnizorii.

![Filtrul tipurilor de cont](images/fpv_01_filtru_cont.png)

## 3. Găsiți partenerul

- În câmpul **Căutare**, introduceți o parte din numele partenerului.
- Apăsați săgeata din fața partenerului. Odoo afișează câte un grup pentru fiecare valută.

:::{note}
Rândul de total de sus rămâne pentru toți partenerii, chiar dacă ați căutat un partener.
:::

![Parteneri externi, cu grupurile Valută EUR și Valută USD](images/fpv_02_partener_valute.png)

## 4. Citiți coloanele în valută

- Desfaceți grupul valutei ca să vedeți documentele.

Coloanele din dreapta sunt:

- **Valută**: suma documentului în moneda lui;
- **Debit Valută** și **Credit Valută**: rulajele în valută;
- **Sold Valută**: soldul în valută.

Fiecare valută are soldul ei. Soldul în lei al partenerului adună toate valutele. Când partenerul are mai multe valute, rândul lui nu are sold în valută.

Un sold negativ înseamnă de regulă o sumă de plătit, iar un sold pozitiv o sumă de încasat.

În exemplu, clientul are factura de 1.000 EUR, o încasare de 400 EUR și sold 600 EUR. Liniile de diferență de curs schimbă numai soldul în lei.

![Mișcările în EUR ale clientului, cu coloanele Valută și Sold Valută](images/fpv_03_miscari_valuta.png)

## 5. Exportați documentele

- Pentru confirmarea de la sfârșitul anului, selectați perioada până la 31 decembrie. Faceți întâi reevaluarea valutară, ca soldul în lei să fie la zi.
- Căutați partenerul înainte de export, altfel documentul conține toți partenerii din perioadă.
- Pentru partener, apăsați **Confirmare sold (PDF)**.
- Pentru verificarea internă, apăsați **Fișă în valută (PDF)**.

![Butoanele de export Confirmare sold și Fișă în valută](images/fpv_04_butoane_pdf.png)

**Confirmare sold (PDF)** conține câte un rând pentru fiecare valută, în valută și în lei, textul de confirmare și locurile de semnătură. Trimiteți-l partenerului dumneavoastră. Odoo doar descarcă fișierul.

![Extrasul de cont cu confirmarea soldului în EUR și USD](images/fpv_05_confirmare_sold.png)

**Fișă în valută (PDF)** este o fișă de cont clasică, numai în valută. Are câte o pagină pentru fiecare partener, cont și valută.

![Fișa contului 401100 în EUR](images/fpv_06_fisa_in_valuta.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Partenerul este și client, și furnizor. | Confirmarea are rânduri separate pentru creanțe și datorii. Confirmați fiecare rând. |
| Partenerul are avansuri (409 sau 419). | Avansul apare pe rând separat în confirmare. Confirmați fiecare rând separat. Totalul din raport include și avansul. |
| Coloanele în valută sunt goale. | Tranzacția este în lei. |
| Exportul fișei în valută depășește 100 de fișe. | Restrângeți perioada sau căutați un partener. |
| Aveți nevoie de raportul complet. | Apăsați **Tipăriți** pentru PDF. |

**Proces:** CB026
