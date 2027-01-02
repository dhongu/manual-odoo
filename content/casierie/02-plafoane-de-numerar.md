# Plafoanele de numerar

Odoo verifică plafoanele din Legea 70/2015 la confirmarea fiecărei plăți și încasări în numerar. Dacă operațiunea depășește un plafon, Odoo blochează confirmarea și afișează plafonul depășit.

Verificarea se aplică documentelor **Încasare** și **Plată** care au partener. Mișcările făcute cu butonul **Operație** din registrul de casă nu sunt verificate.

Verificarea se face înainte de generarea notei contabile, deci nu rămân note de stornat.

## Plafoanele verificate

| Plafon | Valoare implicită | Ce face Odoo |
|---|---|---|
| Încasări și plăți cu o firmă, PFA, întreprindere individuală sau liber-profesionist, pe zi | 5.000 lei | blochează operațiunea |
| Încasări și plăți cu o persoană fizică, pe zi | 10.000 lei | blochează operațiunea |
| Total plăți către firme, PFA, întreprinderi individuale și liber-profesioniști, pe zi | 10.000 lei | blochează operațiunea |
| Numerar pe aceeași factură | plafonul partenerului | blochează operațiunea |
| Soldul casei la sfârșitul zilei | 50.000 lei | creează o alertă, nu blochează |

Odoo stabilește plafonul după codul fiscal al partenerului: cu cod fiscal aplică 5.000 lei, fără cod fiscal aplică 10.000 lei.

:::{important}
Completați codul fiscal pe contactul fiecărei firme și al fiecărui PFA înainte de prima operațiune în numerar. Altfel, Odoo permite 10.000 lei, deși legea permite 5.000 lei.
:::

Legea prevede o amendă de 25% din suma care depășește plafonul, dar nu mai puțin de 500 lei.

:::{warning}
Legea interzice numerarul la împrumuturile cu persoane fizice, inclusiv la restituirea lor, indiferent de sumă. De exemplu, asociatul nu poate împrumuta firma în numerar. Odoo nu verifică această regulă.
:::

Odoo adună separat încasările și separat plățile în numerar din aceeași zi cu același partener. Dacă partenerul este o companie cu mai multe contacte, Odoo adună operațiunile tuturor contactelor.

Sumele în valută se convertesc în moneda companiei la data plății. Plățile din jurnalele de bancă nu se verifică.

Odoo verifică zilnic soldul fiecărei case și trimite alerta responsabilului de trezorerie. Depuneți la bancă suma peste plafon în cel mult două zile lucrătoare. Legea admite depășirea timp de trei zile lucrătoare pentru salarii și alte operațiuni cu persoane fizice.

## Înainte de a începe

- Verificați că aveți dreptul de a modifica setările aplicației **Contabilitate**.
- Verificați că țara fiscală a companiei este România, deoarece Odoo verifică plafoanele doar pentru aceste companii.

## 1. Verificați plafoanele

- În aplicația **Contabilitate**, deschideți meniul **Configurare → Setări** și găsiți secțiunea **Casierie și bancă (RO)**.
- În grupul **Plafoane numerar (Legea 70/2015)**, verificați că opțiunea **Impune plafoane numerar (Legea 70/2015)** este bifată.
- Selectați **Responsabilul de trezorerie**. Fără el, Odoo nu trimite alerta de sold.
- Verificați valorile celor patru plafoane și salvați.

:::{warning}
Modificați plafoanele doar împreună cu contabilul. Un plafon modificat se aplică tuturor partenerilor, atât la încasări, cât și la plăți. Dacă debifați opțiunea, Odoo nu mai blochează nicio operațiune.
:::

Legea prevede plafoane mai mari pentru unele magazine:

- Magazinele cash and carry pot încasa 10.000 lei pe zi de la o firmă. Plafonul plăților către furnizorii obișnuiți rămâne 5.000 lei.
- Magazinele cash and carry, supermagazinele și hipermagazinele pot avea în casă 500.000 lei la sfârșitul zilei.

![Secțiunea Casierie și bancă (RO) din setări, cu alerta de tranzacții nereconciliate și plafoanele de numerar](images/cb_01_setari.png)

## 2. Înregistrați o plată în numerar sub plafon

- Deschideți meniul **Furnizori → Plăți** și creați o plată în jurnalul casei, de exemplu de 4.000 lei.
- Apăsați **Confirmă**.

Odoo confirmă plata, deoarece totalul zilei cu acest partener este sub 5.000 lei.

![Plată în numerar de 4.000 lei către o persoană juridică, confirmată](images/cb_02_plata_numerar.png)

## 3. Ce se întâmplă la depășirea plafonului zilnic

Dacă în aceeași zi confirmați o a doua plată de 1.500 lei către același partener, totalul zilei ajunge la 5.500 lei. Odoo blochează plata și afișează plafonul, partenerul, data și totalul.

![Mesajul de blocare la depășirea plafonului zilnic pentru un partener](images/cb_03_eroare_plafon.png)

Pentru a continua, plătiți diferența prin bancă sau în altă zi.

:::{important}
Dacă suma ține de aceeași factură, plata în altă zi nu este permisă. Vedeți pasul 4.
:::

## 4. Ce se întâmplă la o factură peste plafon

O factură cu valoare peste plafon se achită în numerar cel mult până la plafon. Diferența se achită prin bancă, chiar dacă plățile sunt în zile diferite.

:::{tip}
Plătiți partea în numerar într-o singură tranșă, deoarece legea interzice plățile fragmentate. Odoo permite mai multe tranșe dacă împreună nu depășesc plafonul.
:::

Exemplu, pentru o factură de 12.100 lei către o firmă:

| Plata | Sumă | Rezultat |
|---|---|---|
| numerar | 4.000 lei | permisă |
| bancă | 6.000 lei | permisă |
| numerar, restul | 2.100 lei | blocată: numerarul pe factură ajunge la 6.100 lei |
| bancă, restul | 2.100 lei | permisă |

- Deschideți factura și apăsați **Plătește**.

![Fereastra de plată deschisă pe factură, cu restul de 2.100 lei propus în jurnalul casei](images/cb_04_factura_inregistrare_plata.png)

- Dacă jurnalul propus este al casei și numerarul pe factură depășește plafonul, selectați un jurnal de bancă.
- Apăsați **Crează plata**.

Dacă păstrați jurnalul casei, Odoo blochează plata și afișează suma maximă care se poate achita în numerar.

![Mesajul de blocare a plății fragmentate în numerar pe o factură peste plafon](images/cb_05_eroare_fragmentare.png)

Regula se aplică oricărei plăți în numerar pe factură, nu doar celei de-a doua. O factură sub plafon se poate achita integral în numerar, dacă totalul zilei cu partenerul nu depășește plafonul.

Odoo face această verificare doar când plata este reconciliată cu factura. Înregistrați plata cu butonul **Plătește** de pe factură.

## Situații pe care Odoo nu le tratează separat

| Situația | Ce prevede legea | Ce face Odoo |
|---|---|---|
| Vânzare în rate către o persoană fizică | permite ratele în numerar la o factură peste 10.000 lei | blochează ratele care depășesc plafonul pe factură |
| Restituire către o persoană fizică fără cont bancar | permite restituirea integrală în numerar, pe baza declarației persoanei | blochează suma peste 10.000 lei |
| Avans spre decontare | cel mult 5.000 lei pe zi pentru plățile făcute de fiecare persoană din avans | nu verifică aceste plăți |
| Taxe plătite la buget | nu prevede plafon | blochează suma peste plafon, dacă o înregistrați ca **Plată** |

În aceste situații, cereți sfatul contabilului înainte de operațiune.

## Cazuri speciale

| Mesajul începe cu | Cauza | Ce faceți |
|---|---|---|
| „Legea 70/2015: plafonul zilnic de numerar per partener” | Totalul zilei cu partenerul depășește 5.000 lei sau 10.000 lei | Plătiți diferența prin bancă |
| „Legea 70/2015: plafonul total zilnic al plăților în numerar către persoane juridice” | Plățile zilei către partenerii cu cod fiscal depășesc 10.000 lei | Plătiți prin bancă sau în altă zi, dar nu pentru aceeași factură |
| „Legea 70/2015 (plăți fragmentate)” | Numerarul pe factură depășește plafonul | Achitați diferența facturii prin bancă |

Dacă Odoo blochează o plată care se face prin bancă, verificați jurnalul plății. Un jurnal de tip **Numerar** intră în verificare, chiar dacă operațiunea este bancară.

Dacă Odoo nu blochează o operațiune de peste 5.000 lei cu o firmă, verificați codul fiscal de pe contactul ei.
