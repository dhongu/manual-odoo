# Decont de cheltuieli din avans de trezorerie (542) și diurnă

Decontul arată cum a cheltuit angajatul banii primiți pentru o deplasare sau o activitate de serviciu. Odoo calculează diferența și generează notele contabile.

Ecranele apar numai dacă funcția de decont este instalată. Calculul plafonului de diurnă este o funcție separată.

Dacă angajatul a plătit din banii lui, fără avans, puteți folosi aplicația **Cheltuieli**. Vedeți [Înregistrare cheltuială nouă](../cheltuieli/inregistrare-cheltuiala-noua.md).

## Moduri de decontare

| Mod | Cum primește angajatul banii |
|---|---|
| **Numerar** | Avansul iese din casă. |
| **Virament (card personal)** | Avansul se virează pe cardul angajatului. |
| **Card de firmă** | Nu există avans. Vedeți [Decont cu card de firmă și sold 542](decont-de-cheltuieli-card-de-firma-si-sold-542.md). |

## Înainte de a începe

- Contul 542 are bifa **Permite reconcilierea**.
- Aveți un jurnal de tip **Diverse** cu contul implicit 542, de exemplu **Avansuri de trezorerie**.
- Aveți jurnalul de casă (5311) sau de bancă. La virament, metodele de plată au contul 5125.
- Angajatul are **Contact de lucru** pe fișa sa.
- Furnizorii au cont de datorii (401).
- Utilizatorul are rolul potrivit: **Angajat** (deconturile proprii), **Aprobator** (butonul **Avans**) sau **Contabil** (butonul **Validează**).

## 1. Creați decontul

- Deschideți **Contabilitate → Furnizori → Decont Cheltuieli** și apăsați **Nou(ă)**.
- Selectați **Angajat** ①, **Mod de decontare** ② și **Jurnal de plată** ③.
- Completați **Dată avans** ④, **Dată cheltuială** ⑤, **Ordin deplasare** ⑥ și **Avans** ⑦.
- Pentru diurnă, completați **Zile** ⑧ și **Diurnă** ⑨ (suma pe zi). Valoarea de 42,50 lei este propunerea Odoo, nu plafonul neimpozabil, care este de 57,50 lei.

![Decontul în starea Ciornă, cu angajatul, modul de decontare, jurnalul de plată, avansul, ordinul de deplasare, diurna și butonul Avans](images/dct_01_decont_ciorna.png)

- Deschideți pagina **Alte informații** ①.
- Selectați **Jurnal avansuri (542)** ② și verificați **Jurnal diurnă** ③.

![Pagina Alte informații, cu jurnalul de avansuri și jurnalul de diurnă](images/dct_12_alte_informatii.png)

Fără **Jurnal avansuri (542)**, butonul **Avans** dă eroarea **Lipsește contul necesar pe linia contabilă**.

## 2. Acordați avansul

:::{warning}
**Avans** postează direct nota contabilă a avansului.
:::

- Apăsați **Avans** (⑩ în prima imagine). Decontul primește numărul **DEC/…** și trece în starea **Avans** ①.

La avansuri pentru deplasare, completați **Data întoarcerii / încheierii** ②. Odoo calculează **Termen de justificare** ③: 3 zile lucrătoare de la întoarcere. Pentru cheltuieli în localitate, termenul este de 4 zile lucrătoare de la primirea avansului.

Banii necheltuiți se restituie mai devreme: la deplasări, în ziua lucrătoare a întoarcerii.

![Decontul în starea Avans, cu numărul și termenul de justificare](images/dct_02_avans_acordat.png)

La virament, nota de avans este 542 = 5125. Ea se închide cu 5121 la reconcilierea extrasului.

Când termenul este depășit, Odoo afișează o bandă roșie și creează o activitate pentru responsabil. Dacă angajatul are un avans nejustificat, Odoo afișează un avertisment. Regula generală interzice un avans nou până la justificarea celui vechi.

## 3. Introduceți cheltuielile

- În pagina **Descriere**, apăsați **Adăugă o linie** ① pentru fiecare document.
- Pe linie ②, completați **Dată**, **Referință** și **Total** (suma de pe document, cu TVA).
- Selectați **Taxă**, **Furnizor** și **Cont cheltuieli implicit**.
- Selectați **Tip**.

Contul propus este 623 (protocol). Pentru deplasări, selectați 625.

![Liniile de cheltuieli, cu totalul, taxa și contul de cheltuială](images/dct_03_linii_cheltuieli.png)

| Tip | Când îl folosiți | Nota la validare |
|---|---|---|
| **Cheltuieli** | Bon sau factură. | Chitanță de achiziție și decontare din avans. |
| **Diurnă** | O diurnă în plus față de cea din antet. | 625 = 542 |
| **Plată furnizor** | Angajatul a plătit o factură a firmei. | 401 = 542 |

:::{important}
Puneți taxă numai dacă documentul dă drept de deducere. Aceasta înseamnă o factură pe numele firmei sau un bon fiscal de cel mult 100 euro, cu TVA inclus. Pe bon, codul de TVA al firmei trebuie să fie tipărit de casa de marcat. În exemplu, cazarea și trenul au factură pe numele firmei.
:::

La **Plată furnizor**, butonul **Facturi plătite** deschide facturile furnizorului. Partea nealocată devine avans la furnizor, pe contul 4092. Pentru bunuri sau imobilizări, reclasificați suma pe contul de avansuri potrivit.

## 4. Verificați diferența și validați

**Diferență** = cheltuieli + diurnă − avans. O valoare negativă înseamnă că angajatul restituie restul.

:::{warning}
**Validează** postează direct toate notele contabile.
:::

- Verificați **Diferență** ①.
- Apăsați **Validează** ②.

![Diferența de restituit și butonul Validează](images/dct_04_diferenta_validare.png)

Decontul trece în **Efectuat**. Pagina **Chitanțe** are o chitanță pentru fiecare linie de cheltuieli.

![Pagina Chitanțe, cu chitanțele de cazare și de tren](images/dct_05_chitante.png)

Pagina **Elemente jurnal** arată toate liniile contabile.

![Elementele de jurnal ale decontului, cu avansul, chitanțele, decontarea, diurna și restituirea](images/dct_06_elemente_jurnal.png)

În exemplu, avansul este de 1.000 lei, iar angajatul restituie 239 lei:

| Operațiune | Debit | Credit | Sumă (lei) |
|---|---|---|---|
| Avans prin virament | 542000 | 512500 | 1.000,00 |
| Chitanță cazare | 625000 + 442600 | 401100 | 500,00 + 55,00 |
| Chitanță tren | 625000 + 442600 | 401100 | 100,00 + 21,00 |
| Decontare din avans | 401100 | 542000 | 555,00 și 121,00 |
| Diurnă 2 zile × 42,50 | 625000 | 542000 | 85,00 |
| Restituire diferență | 512500 | 542000 | 239,00 |

După validare, soldul contului 542 pentru acest decont este zero.

La virament, verificați că restituirea apare în extras. Până atunci, suma rămâne pe 5125.

## 5. Verificați plafonul diurnei

Cu funcția de plafon instalată, secțiunea **Calcul fiscal diurnă** arată **Limită neimpozabilă/zi** și **Surplus impozabil (venit salarial)**.

- Verificați **Tip deplasare** ① și **Cuantum legal aplicabil** ②.
- Comparați diurna cu **Limită neimpozabilă/zi** ③.
- Dacă apare banda galbenă, transmiteți surplusul ④ la salarii.

:::{important}
La orice deplasare externă, comparați **Cuantum legal aplicabil** cu anexa HG 518/1995 în vigoare și corectați-l dacă diferă. Valorile propuse de Odoo pot depăși anexa:
:::

| Țara | Propus de Odoo, pe zi | În anexă, pe zi |
|---|---:|---:|
| Germania, Franța, Italia | 65 de euro | 35 de euro |
| Ungaria | 50 de euro | 35 de euro |
| Regatul Unit | 60 de lire | 35 de euro |
| SUA | 60 de dolari | 53 de dolari |
| Țară fără valoare proprie în Odoo | 50 de euro | verificați anexa |

![Decontul cu diurnă peste plafon, cu avertismentul și surplusul impozabil](images/dct_07_diurna_peste_plafon.png)

În exemplu, 2 zile × 80 lei fac 160 lei. Limita este de 115 lei, deci surplusul este de 45 lei.

:::{important}
Fără legătura cu salarizarea Odoo, banda spune că surplusul se plătește prin fluturaș, dar decontul contează și plătește toată diurna introdusă. Surplusul rămâne venit din salarii: se impozitează și intră în contribuții, dar nu se plătește a doua oară. Odoo înregistrează toată diurna pe 625 = 542. Stabiliți prin politica contabilă dacă este necesară o corecție.
:::

Cu legătura instalată, decontul plătește numai partea neimpozabilă, iar surplusul ajunge în fluturaș.

Diurna neimpozabilă este limitată și la 3 salarii de bază, calculate pe zilele de deplasare. Se aplică plafonul mai mic. Fără legătura cu salarizarea, Odoo nu verifică acest plafon; verificați-l la salarizare. La deplasările externe, verificați manual plafonul de 3 salarii.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Decont validat greșit. | Apăsați **Invalidare**. Odoo șterge toate notele, inclusiv avansul. Refaceți pașii. |
| Luna este închisă sau TVA este declarată. | Nu folosiți **Invalidare**. Corectați prin note de stornare. |
| Tipărire. | Meniul de acțiuni → **Tipărire → Tipărire decont cheltuieli**. |
| Avans în numerar. | Plățile din avans sunt limitate la 5.000 lei pe zi pentru fiecare persoană. Avansul intră și în plafonul zilnic de plăți al firmei. |
| Decont în valută. | Moneda vine din jurnalul de plată. Diferențele de curs rămase merg pe 665 sau 765. |
| Bon fără codul de TVA al firmei sau peste 100 de euro. | Cereți factură. Altfel, introduceți linia fără taxă. |
| La 31.12 rămân solduri pe 542. | Avansurile nedecontate ale angajaților se trec din 542 în 4282, cele ale altor persoane în 461. Faceți manual nota 4282 = 542 sau 461 = 542. |
| Mesajul **Setați un cont de plăți în curs plăți (5125)…** | Puneți contul 5125 pe metoda de plată a jurnalului de bancă. |
| Mesajul **Lipsește contul necesar pe linia contabilă**. | Completați **Jurnal avansuri (542)** în pagina **Alte informații**. |
| Lipsesc butoanele **Avans** sau **Validează**. | Verificați rolul utilizatorului. |

Pentru cardul de firmă și varianta cu soldul 542 urmărit pe angajat, vedeți [Decont cu card de firmă și sold 542](decont-de-cheltuieli-card-de-firma-si-sold-542.md).

**Proces:** CB022
