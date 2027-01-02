# Rapoarte de producție standard

Rapoartele arată cantitățile fabricate, costurile și duratele, ca grafic sau ca tabel pivot.

## Înainte de a începe

- Aveți comenzi de producție efectuate (vedeți [Comenzi de producție](comenzi-de-productie.md)).
- Pentru analiza pe centre de lucru, activați **Comenzi de lucru** (vedeți [Gestionare comenzi de lucru](gestionare-comenzi-de-lucru.md)).

Raportul de producție include numai comenzile în starea **Efectuat**.

## 1. Deschideți analiza producției

- Deschideți **Producție → Raportare → Analiză producție**.
- Comutați între **Grafic** și **Pivot**.
- În grafic, apăsați butonul indicatorului și selectați, de exemplu, **Cost total**.

![Graficul analizei de producție, cu butoanele de vizualizare și indicatorul încadrate](images/rpr_01_grafic.png)

## 2. Filtrați și grupați

Implicit, raportul filtrează după **Dată sfârșit** din anul curent.

- Deschideți panoul de căutare.
- Selectați perioada din **Filtre**.
- Selectați **Produs** sau **Dată sfârșit** din **Grupează după**.

![Panoul de căutare deschis, cu filtrele de dată și grupările încadrate](images/rpr_02_filtre.png)

## 3. Analizați în pivot

- Apăsați **Pivot**.
- Apăsați **Indicatori** și bifați coloanele dorite.

![Tabelul pivot pe produse, cu butoanele Indicatori și de descărcare încadrate](images/rpr_03_pivot.png)

![Lista de indicatori a analizei de producție](images/rpr_04_indicatori.png)

| Indicator | Ce arată |
|---|---|
| **Cantitatea cerută**, **Cantitatea obținută** | Cantitatea din comenzi și cantitatea fabricată. |
| **Procentaj randament (%)** | Cantitatea obținută raportată la cea cerută. |
| **Cost total**, **Cost total / unitate** | Costul total și costul mediu pe unitate. |
| **Cost total componentă**, **Cost total operație** | Costul componentelor și al operațiilor. |
| **Cost total al centrului de lucru**, **Cost total al angajaților** | Costul centrelor de lucru și al angajaților. |
| **Durata totală a operațiunilor** | Durata operațiilor. |
| **Număr** | Numărul de înregistrări din raport. |

Indicatorii care conțin „estimat” arată costul estimat, pentru comparație cu cel real.

:::{warning}
Nu adunați costurile pe unitate ale unor produse diferite. În grafic, folosiți **Cost total**.
:::

## 4. Analizați comenzile de lucru

- Deschideți **Producție → Raportare → Comenzi de lucru**.
- Ștergeți filtrul implicit, care arată numai operațiile deschise.
- Grupați după **Centru de lucru** sau după **Produs**.
- Selectați indicatorul **Durată**, în minute, sau **Durată estimată**.

![Analiza comenzilor de lucru pe centru, cu vizualizările, gruparea și indicatorul Durată încadrate](images/rpr_05_comenzi_lucru.png)

## 5. Exportați datele (opțional)

- În pivot, apăsați **Descărcați xlsx**.

Butonul **Foaie de calcul** inserează raportul într-o foaie de calcul Odoo, dacă aveți această aplicație.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Raportul este gol. | Verificați filtrul de dată și starea comenzilor. |
| Ați dezmembrat produse. | Cantitatea obținută din raport nu scade. Vedeți [Gestionare comenzi de dezmembrare](gestionare-comenzi-de-dezmembrare.md). |

**Proces:** PD009
