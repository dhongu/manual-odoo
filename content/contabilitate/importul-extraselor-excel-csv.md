# Importul extraselor din Excel și CSV

Unele bănci dau extrasul numai în Excel sau CSV. Odoo îl poate importa, dar trebuie să îi spuneți ce conține fiecare coloană. Acest articol arată potrivirea coloanelor, fișierul de la ING și tranzacțiile în valută.

Pentru fișierele MT940 și pentru verificarea soldurilor, vedeți [Importul extraselor bancare](importul-extraselor-bancare.md). Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

## Înainte de a începe

- Jurnalul de bancă are IBAN-ul firmei, iar **Feed-uri bancare** este pe **Manual**.
- Fișierul are un rând de antet și rânduri ordonate după dată, crescător sau descrescător.
- Partenerii au în Odoo același nume ca în fișier.
- Coloana cu data este formatată ca dată în Excel.

## 1. Încărcați fișierul

- Pe cardul băncii, apăsați **Tranzacții**, apoi **Încărcare**.
- Alegeți fișierul. Puteți folosi și **⋮ → Importă fișier** de pe card.

## 2. Potriviți coloanele

- La fiecare coloană din fișier, alegeți **Câmp Odoo** ①:
  - data la **Dată**;
  - descrierea la **Eticheta**;
  - numele plătitorului sau beneficiarului la **Nume partener**;
  - suma, cu plus la încasare și minus la plată, la **Valoare** (sau **Debit** și **Credit**);
  - soldul de după fiecare tranzacție la **Cumulative Balance**. Din el, Odoo ia soldul inițial și final.
- Apăsați **Test** ②. Dacă apare **Totul pare valabil.**, apăsați **Importă** ③.

![Coloanele fișierului Excel potrivite cu câmpurile Odoo](images/iex2_01.png)

Odoo ține minte potrivirea, deci la următorul extras de la aceeași bancă o propune singur. Pentru CSV, verificați în stânga **Separator**, **Separator pentru mii**, **Separator zecimal** și **Formatul datei**. Un separator greșit poate înmulți sumele cu 100, iar **Test** nu vă avertizează.

## 3. Verificați partenerii și soldul

În exemplu, extrasul pornește de la 20.000,00 lei. Are încasări de 1.210,00 și 2.420,00 lei, o plată de 605,00 lei și un comision de 15,00 lei, deci se încheie la 23.010,00 lei.

Odoo caută partenerul după nume, fără să țină cont de majuscule. Fără nume, îl caută după numărul comenzii de vânzare, dacă aplicația **Vânzări** este instalată și eticheta este exact numărul comenzii ①. Liniile rămase fără partener le completați cu **Setează partenerul** ②.

![Liniile importate din Excel, cu partenerii găsiți](images/iex2_02.png)

Dacă două fișe de partener au același nume, linia poate primi oricare dintre ele. Verificați partenerul și unificați fișele duble.

O încasare înainte de livrare este un avans. Emiteți [factura de avans](facturi-de-avans-cu-tva-clienti-419-si-furnizori-4091.md) cel târziu în ziua de 15 a lunii următoare încasării. TVA se datorează de la încasare, dacă factura nu a fost emisă mai devreme.

## 4. Evitați dublurile

La Excel și CSV obișnuite, tranzacțiile nu au referință, deci Odoo le importă din nou de fiecare dată. Înainte de import, verificați în **Extrase** până la ce dată aveți tranzacții și păstrați în fișier numai rândurile noi.

Dacă ați importat de două ori, al doilea extras apare cu roșu ①, fiindcă soldul lui inițial nu continuă extrasul anterior.

![Două extrase identice, cu dublura scrisă cu roșu](images/iex2_04.png)

- În lista **Extrase bancă**, selectați dublura și alegeți **Acțiuni → Șterge**.
- În **Potrivire bancă**, ștergeți apoi tranzacțiile duble cu **⋮ → Șterge tranzacția**.

## 5. Importați fișierul ING

Încărcați CSV-ul „Istoric conturi” exact cum l-ați descărcat din ING Business. Odoo îl recunoaște și îl importă direct, fără potrivirea coloanelor. Extrasul primește soldurile din fișier, iar partenerul este căutat după codul fiscal. Dacă același cod fiscal apare la doi parteneri, linia rămâne fără partener.

![Extrasul ING importat, cu partenerii și comisionul](images/iex2_03.png)

La reimport, Odoo afișează **Ați importat deja acel fișier.**

## 6. Tranzacții în valută pe contul în lei

Unele extrase ale unui cont în lei conțin plăți în euro sau în altă monedă. Fișierul are atunci o coloană cu suma în valută și una cu codul monedei, iar Odoo calculează suma în lei.

Înainte de import:

- activați moneda în **Contabilitate → Configurare → Contabilitate → Valute**;
- verificați [cursurile](monede-si-cursuri.md) din perioada extrasului;
- puneți în fișier sumele cu **punct** la zecimale, de exemplu `-200.00`, fără separator de mii;
- nu puneți coloana cu moneda prima în fișier.

La import:

- potriviți coloana cu suma în valută la **Valoare în valută** ① și codul monedei la **Monedă străină** ②;
- alegeți **Punct** la **Separator zecimal** ③ și **Virgulă** la **Separator pentru mii**;
- apăsați **Test**, apoi **Importă**.

![Potrivirea coloanelor în valută și separatorul zecimal Punct](images/iex2_05.png)

:::{important}
Cu virgulă la zecimale, importul se oprește cu o eroare. Cu punct în fișier și separatorul lăsat pe **Virgulă**, sumele ies greșite, fără avertisment.
:::

Odoo calculează suma în lei cu ultimul curs înregistrat înaintea datei tranzacției. Verificați că este cursul BNR din ultima zi bancară anterioară (vedeți [Monede și cursuri de schimb](monede-si-cursuri.md)). În exemplu, 200,00 euro din 18 decembrie, la cursul de 5,10 lei din 17 decembrie, dau 1.020,00 lei. Comisionul de 12,50 lei este deja în lei. Soldul trece de la 23.010,00 la 21.977,50 lei.

Comparați suma în lei cu cea din extrasul băncii. Banca folosește de obicei cursul ei, iar contul în lei trebuie să scadă exact cu suma debitată de bancă. Dacă suma diferă:

- deschideți extrasul din lista **Extrase bancă**;
- corectați **Valoare** pe linia tranzacției, înainte de reconciliere. Suma în valută rămâne neschimbată;
- corectați **Sold final** după extrasul băncii și salvați.

Dacă fișierul are deja suma în lei pentru fiecare rând, potriviți numai coloana în lei.

La reconcilierea cu o factură în valută, Odoo înregistrează diferența de curs în contul 665, dacă este nefavorabilă, sau 765, dacă este favorabilă.

Dacă întregul cont este în euro, folosiți un jurnal cu **Moneda** EUR și un cont 5124. Treceți sumele în euro la **Valoare**; Odoo calculează echivalentul în lei pentru contabilitate.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Apare **Rândurile trebuie să fie sortate după dată.** | Sortați fișierul și încărcați-l din nou. |
| Apare **Format de celulă invalid** la dată. | Formatați coloana ca dată și salvați fișierul din nou. |
| Suma în lei este egală cu suma în valută. | Moneda nu are curs. Ștergeți extrasul, completați cursul și importați din nou. |
| Lipsesc rândurile în valută. | Activați moneda și mutați coloana cu moneda după altă coloană. |
| Partenerul nu este găsit, deși există. | Numele diferă, de exemplu „SRL” și „S.R.L.”. Alegeți partenerul manual. |

## Articole conexe

- [Importul extraselor bancare](importul-extraselor-bancare.md)
- [Reconcilieri extrase standard Odoo](reconcilieri-extrase-standard-odoo.md)
- [Monede și cursuri de schimb](monede-si-cursuri.md)
