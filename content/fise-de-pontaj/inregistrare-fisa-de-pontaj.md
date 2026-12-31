# Înregistrare fișă de pontaj

O fișă de pontaj arată cât timp ați lucrat, la ce proiect, la ce sarcină și în ce zi.

## Înainte de a începe

- Aplicația **Fișe de pontaj** este instalată.
- Contul dumneavoastră este legat de un angajat.
- Proiectul are **Fișe de pontaj** activate în setări.

## 1. Deschideți pontajele

- Deschideți **Fișe de pontaj → Fișe de pontaj → Pontajele mele**.

Odoo afișează o grilă cu o linie pentru fiecare proiect și sarcină, și o coloană pentru fiecare zi. Sus vedeți orele din lună.

- Ca să schimbați perioada (1), folosiți lista **Săptămână** și săgețile.
- Apăsați **Adăugați o linie** (2).

![Grila de pontaj pe săptămână, cu selectorul de perioadă și butonul Adăugați o linie](images/pon_01_grila.png)

## 2. Completați linia

- Selectați **Proiect** (1).
- Selectați **Sarcină** (2), dacă aveți una.
- Verificați **Dată** (3).
- Completați **Timp consumat** (4), de exemplu **2:30**.
- Scrieți în câmpul liber ce ați lucrat.
- Apăsați **Salvează** (5).

![Fereastra Înregistrare nouă, cu proiectul, sarcina, data, timpul consumat și descrierea](images/pon_02_fereastra.png)

La un proiect facturabil, Odoo completează **Poziție comandă de vânzare**.

## 3. Verificați grila

Linia apare în grilă, în coloana zilei. Puteți modifica orele direct în celulă.

![Grila cu linia nouă pentru sarcina Comandă mobilier](images/pon_03_grila_completata.png)

## 4. Deschideți lista

- Apăsați pictograma de listă din dreapta sus.

Lista arată fiecare înregistrare cu data, proiectul, sarcina, descrierea și timpul. De aici puteți modifica o înregistrare.

![Lista pontajelor, cu trei înregistrări și totalul orelor](images/pon_04_lista.png)

## 5. Adăugați pontajul din sarcină

- Deschideți sarcina din aplicația **Proiect**.
- Deschideți pagina **Fișe de pontaj** (1).
- Apăsați **Adăugă o linie** (2) și completați data, angajatul, descrierea și timpul.
- Salvați sarcina.

![Pagina Fișe de pontaj a sarcinii, cu linia adăugată](images/pon_05_pontaj_din_sarcina.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu puteți adăuga pontaj pe un proiect | Verificați în setările proiectului că **Fișe de pontaj** este bifat. |
| Responsabilul verifică pontajele | Folosește meniul **De validat**. Opțiunea apare numai pentru cine are dreptul. |
| Totalul din grilă apare cu roșu | Orele pontate sunt sub programul angajatului pentru perioada respectivă. |

Documentația Odoo: [Rate de facturare](https://www.odoo.com/documentation/20.0/ro/applications/services/timesheets/billing_rates.html).

**Proces:** FDP001
