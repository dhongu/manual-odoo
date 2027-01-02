# Configurarea jurnalelor

Jurnalul grupează înregistrările de același fel și dă numărul fiecărui document. Seria facturilor, conturile implicite și metodele de plată se stabilesc toate pe jurnal.

## Înainte de a începe

- Planul de conturi este verificat (vedeți [Administrarea planului de conturi](plan-de-conturi.md)).
- Aveți decizia internă cu seriile și numerele de facturi ale firmei.
- Aveți lista conturilor bancare și a caselor firmei, inclusiv cele în valută.
- Aveți dreptul **Administrator** în aplicația **Contabilitate**.

## 1. Verificați jurnalele existente

Localizarea românească aduce jurnalele de bază, deci pentru început verificați-le pe acestea.

- Deschideți **Contabilitate → Configurare → Contabilitate → Jurnale**.
- Comparați lista cu activitatea firmei și notați ce jurnale lipsesc, de exemplu câte unul pentru fiecare cont bancar.

![Lista jurnalelor cu tipul, prefixul și contul implicit](images/jur_01_lista.png)

Tipul jurnalului decide unde îl puteți folosi:

- **Vânzări** și **Achiziții**: facturile emise și facturile primite;
- **Bancă**, **Numerar** și **Carte de credit**: încasările și plățile;
- **Diverse**: notele contabile, diferențele de curs, închiderile de lună.

## 2. Configurați un jurnal de vânzări

Creați un jurnal separat dacă firma folosește mai multe serii de facturi, de exemplu una pentru magazin și una pentru distribuție.

- Apăsați **Nou(ă)**, scrieți denumirea și alegeți **Vânzări** la **Tip** ①.
- Completați **Prefix Secvență** ② cu seria facturilor. Prefixul trebuie să fie diferit de al celorlalte jurnale ale companiei.
- La **Cont de Venituri Implicit** ③, alegeți contul folosit când produsul nu are unul propriu.
- Bifați **Secvență dedicată notelor de credit** ④ dacă facturile storno au numerotare separată.

![Jurnalul de vânzări cu tipul, prefixul, contul de venituri și secvența notelor de credit](images/jur_02_vanzari.png)

## 3. Stabiliți primul număr de factură

Odoo propune un număr de forma prefix, an și număr de ordine. Dacă firma continuă o serie începută în alt program, schimbați numărul pe prima factură.

- Creați prima factură în jurnalul nou și lăsați-o în ciornă.
- Înlocuiți numărul propus cu cel dorit, de exemplu **FCTD-00150**, apoi confirmați factura.
- Creați a doua factură și verificați că numărul continuă corect, în exemplul nostru cu **FCTD-00151**.

:::{important}
Verificați cu grijă prima factură, deoarece toate numerele următoare îi preiau forma.
:::

## 4. Completați configurările avansate

Aici se află opțiunile de protecție și datele cerute de declarația 394.

- Deschideți pagina **Configurari Avansate** a jurnalului de vânzări.
- Bifați **Securizează înregistrările postate cu Hash** ① numai la cererea contabilului. Facturile securizate nu mai pot reveni în ciornă.
- La **D394 – Plaje de facturi**, adăugați seria și intervalul de numere din decizia internă, dacă firma depune această declarație.

![Configurările avansate ale jurnalului de vânzări, cu securizarea și plajele pentru D394](images/jur_03_avansate.png)

## 5. Configurați jurnalele de bancă și de casă

Fiecare cont bancar și fiecare casă au jurnalul lor, pentru ca soldul din Odoo să poată fi comparat cu extrasul sau cu registrul de casă.

- Creați un jurnal de tip **Bancă** și alegeți la **Cont bancar** ① analiticul băncii din contul 5121, respectiv 5124 la conturile în valută.
- Completați **Numar de cont bancar** ③ cu IBAN-ul, deoarece el apare pe facturi și se folosește la importul extraselor.
- La un cont în valută, completați și **Moneda**, pentru ca extrasul să fie ținut în moneda contului.
- Verificați cu contabilul **Cont Suspensie** ②, **Cont Profit** și **Cont Pierderi**, folosite la sumele încă nelămurite și la diferențe.
- Creați un jurnal de tip **Numerar** pentru fiecare casă, cu analiticul ei din contul 5311 sau 5314.

![Jurnalul de bancă cu contul bancar, contul de suspensie și IBAN-ul](images/jur_04_banca.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare mesajul „Codurile jurnalului trebuie să fie unice pentru fiecare companie.” | Prefixul este folosit de alt jurnal. Alegeți altul, de exemplu cu o literă în plus. |
| Seria reîncepe de la 1 în fiecare an | Numărul conține anul. Stabiliți forma dorită pe prima factură a anului. |
| Un jurnal nu mai este folosit | Deschideți-l, apăsați ⋮ și alegeți **Arhivează**. Documentele vechi rămân neschimbate. |
| Ați greșit jurnalul pe o factură confirmată | Nu schimbați numărul. Corecția o stabilește contabilul, de regulă prin storno. |

## Articole conexe

- [Configurarea metodelor de plată](metode-de-plata.md)
- [Modele de reconciliere](modele-de-reconciliere.md)
- [Declarația 394: generare, verificare și depunere](declaratia-394-d394-generare-verificare-si-depunere.md)

**Proces:** PB002
