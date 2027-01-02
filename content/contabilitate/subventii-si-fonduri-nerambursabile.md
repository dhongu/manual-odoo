# Subvenții și fonduri nerambursabile

O finanțare nerambursabilă (de exemplu PNRR sau fonduri structurale) se urmărește pe un contract de finanțare. Pe contract țineți bugetul, tranșele, cererile de rambursare și trecerea subvenției în venituri.

## Înainte de a începe

- Ecranele apar numai dacă funcția pentru granturi este instalată.
- Creați finanțatorul în **Contacte**, ca societate.
- Creați contul analitic al proiectului în **Contabilitate → Configurare → Contabilitate analitică → Conturi analitice**.
- În planul de conturi, verificați tipul conturilor de subvenții:

| Cont | Tipul corect | Tipul din planul standard |
|---|---|---|
| 475110 | **Datorii Curente** | **Alte venituri** |
| 475120 | **Pasivele Imobilizate** | **Alte venituri** |
| 472100 | **Datorii Curente** | **Pasivele Imobilizate** |
| 445100 | **Active Curente** | **Active non-curent** |

- Pe contul 445100, bifați **Permite reconciliere**. Fără această bifă, tranșa nu se contabilizează.

:::{important}
Cu tipul **Alte venituri**, subvenția amânată apare în rezultat. Corectați tipul înainte de prima tranșă.
:::

## 1. Creați contractul de finanțare

- Deschideți **Contabilitate → Raportare → Granturi → Contracte finanțare** și apăsați **Nou(ă)**.
- Completați **Număr contract finanțare**, **Finanțator** ① și **Program finanțare**.
- La **Tip subvenție** ②, selectați ce finanțează contractul.
- Completați **Data start proiect** ③ și **Data finalizare proiect** ④.
- Completați **Valoare nerambursabilă totală** ⑤ și **Valoare totală proiect** ⑥.
- Verificați **Cont venituri amânate** ⑦, **Cont venituri recunoscute** ⑧ și **Cont subvenții de primit** ⑨.
- La **Cont analitic proiect** ⑩, selectați contul proiectului.

![Contractul AE 001 cu finanțatorul, valoarea nerambursabilă și conturile completate](images/sbv_01_contract.png)

Odoo propune conturile după tipul subvenției:

| Tip subvenție | Venituri amânate | Venituri recunoscute |
|---|---|---|
| Pentru active | 475120 | 758400 |
| De exploatare | 472100 | Alegeți contul 741 potrivit |
| Pentru dobânzi | 472100 | 741800 |
| Mixtă | Nu propune | Nu propune |

Pentru o finanțare mixtă, creați două contracte: unul pentru active și unul pentru cheltuieli.

Contul 475110 este pentru partea care devine venit în cel mult un an, iar 475120 pentru rest. Contractul are un singur cont. Faceți împărțirea prin notă, cel târziu la sfârșitul anului.

Exemplu: 50.000 lei nerambursabil dintr-un proiect de 100.000 lei. **Procent nerambursabil (%)** devine 50.

## 2. Definiți bugetul și excluderile

- La **Conturi excluse explicit** ①, adăugați 442600, dacă TVA este deductibilă.
- La **Furnizori afiliați excluși**, adăugați firmele care nu intră în cererea de rambursare.
- În pagina **Buget pe categorii**, adăugați o linie ② pentru fiecare categorie aprobată.
- Pe linie, completați categoria, bugetul, **Conturi eligibile** și pragul de alertă (implicit 90).

![Contractul în ciornă, cu bugetul pe categorii și contul 442600 exclus](images/sbv_02_buget.png)

O categorie fără conturi eligibile nu apare în cererile de rambursare.

## 3. Aprobați și activați contractul

- După semnare, apăsați **Aprobă** ③. Starea devine **Contractat**.
- La începerea proiectului, apăsați **Activează**. Starea devine **În derulare**.

## 4. Înregistrați tranșa

Tranșa se înregistrează când aveți dreptul la bani, nu când banii intră în bancă. Înregistrați-o numai când condițiile de acordare sunt îndeplinite cu suficientă siguranță.

:::{warning}
Semnarea contractului nu ajunge întotdeauna. Verificați condițiile din contract, de exemplu aprobarea cererii.
:::

- În pagina **Tranșe primite**, apăsați **Adăugă o linie**.
- Completați **Data înregistrării** ①, **Denumire tranșă** ② și **Sumă** ③.
- Lăsați **Stare** pe **Ciornă** și apăsați **Salvează & Închide** ④.

![Fereastra tranșei 1, cu data, denumirea și suma](images/sbv_03_transa.png)

- Salvați contractul.
- În pagina **Tranșe primite** ①, apăsați **Contabilizează** ② pe linia tranșei. Nota se postează direct.

![Tranșa 1 în ciornă, cu butonul Contabilizează](images/sbv_04_contabilizare.png)

Nota din exemplu:

| Cont | Debit | Credit |
|---|---:|---:|
| 445100 Subvenții guvernamentale | 20.000,00 | |
| 475120 Subvenții pentru investiții | | 20.000,00 |

Tranșa este **Contabilizată**, iar la **Încasare** apare **Neîncasată**.

### Încasarea tranșei

- Înregistrați încasarea din extrasul bancar.
- Pe linia de extras, selectați finanțatorul și reconciliați-o cu nota tranșei, pe contul 445100.

| Cont | Debit | Credit |
|---|---:|---:|
| 512101 Bancă | 20.000,00 | |
| 445100 Subvenții guvernamentale | | 20.000,00 |

La **Încasare** ① apare **Încasată**, iar **Rest de încasat** devine zero. La o încasare parțială, apare **Încasată parțial**.

![Tranșa 1 contabilizată și încasată](images/sbv_05_incasata.png)

:::{important}
Nu ștergeți cu coșul de gunoi o tranșă contabilizată. Nota rămâne postată, dar dispare din contract. Pentru corecție, folosiți **Resetează**.
:::

## 5. Înregistrați cheltuielile și actualizați eligibilitatea

- Înregistrați facturile în **Contabilitate → Furnizori → Facturi**.
- Pe liniile proiectului, completați la **Analitic** contul analitic al proiectului, apoi confirmați.
- Pe contract, apăsați **Actualizează eligibilitate** ①.
- Verificați **Realizat (RON)** în pagina **Buget pe categorii** ②.

![Bugetul cu sumele realizate de 30.000 și 18.500 lei](images/sbv_06_eligibilitate.png)

Facturile fără analitic nu se numără. La atingerea pragului de alertă, contractul primește o activitate de avertizare.

## 6. Recunoașteți venitul din subvenție

Subvenția devine venit treptat: la active, odată cu amortizarea; la cheltuieli, odată cu cheltuielile acoperite.

- Pentru cheltuieli deja efectuate, recunoașteți venitul în aceeași lună cu tranșa.
- Pentru o tranșă înregistrată după începerea amortizării, recunoașteți și partea lunilor trecute.

- În pagina **Recunoașteri venituri**, apăsați **Adăugă o linie**.
- Completați **Data** ① (ultima zi a lunii), **Descriere** ② și **Sumă recunoscută** ③.
- Lăsați **Stare** pe **Ciornă** și apăsați **Salvează & Închide** ④.

![Fereastra de recunoaștere a sumei de 673,61 lei](images/sbv_07_recunoastere.png)

- Salvați contractul.
- În pagina **Recunoașteri venituri** ①, apăsați **Contabilizează** ②. Nota se postează direct.

![Recunoașterea de 673,61 lei în ciornă, cu butonul Contabilizează](images/sbv_08_contabilizare.png)

Exemplu: active de 48.500 lei amortizate în 36 de luni dau 1.347,22 lei pe lună. La 50%, venitul lunar este 673,61 lei.

| Cont | Debit | Credit |
|---|---:|---:|
| 475120 Subvenții pentru investiții | 673,61 | |
| 758400 Venituri din subvenții pentru investiții | | 673,61 |

Odoo refuză o sumă mai mare decât **Venituri amânate rămase**. Nu verifică însă dacă luna a fost deja înregistrată. Verificați lista înainte de **Contabilizează**.

Există și o acțiune programată de recunoaștere lunară pentru subvențiile de active, dezactivată implicit. Ea calculează după durata proiectului, nu după amortizare. Nu o activați dacă durata proiectului diferă de durata de amortizare.

Continuarea, cu pașii 7–9, este în [Cererea de rambursare și finalizarea](subventii-cereri-de-rambursare.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați contabilizat o tranșă greșită, neîncasată. | Apăsați **Resetează** pe tranșă, corectați-o și contabilizați-o din nou. |
| Tranșa greșită este deja încasată. | Anulați întâi reconcilierea din extrasul bancar. |
| Ați recunoscut un venit greșit. | Linia nu are buton de anulare. Stabiliți corecția notei prin politica contabilă. |
| **Realizat (RON)** rămâne zero. | Verificați contul analitic de pe facturi și conturile eligibile ale categoriei. |

**Proces:** CB036
