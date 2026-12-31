# Crearea unui nou vehicul

Aplicația **Flotă** ține evidența vehiculelor, a șoferilor și a întreținerii.

Documentația standard Odoo: <https://www.odoo.com/documentation/20.0/ro/applications/hr/fleet/new_vehicle.html>

## Înainte de a începe

- Producătorul și modelul există. Vedeți [Adăugarea unui producător](adaugarea-unui-producator.md) și [Crearea unui model](crearea-unui-model.md).
- Șoferul există ca persoană în contacte, sau îl creați din câmpul **Șofer**.

## 1. Creați vehiculul

- Deschideți **Flotă**. Se deschide lista **Vehicule**.
- Apăsați **Nou(ă)**.

![Lista de vehicule pe etape, cu butonul Nou(ă)](images/fve_01_vehicule.png)

## 2. Completați datele principale

- Completați **Placuță de înmatriculare**.
- Selectați **Model**. Odoo preia categoria și datele tehnice ale modelului.
- Adăugați **Etichete**, dacă folosiți.
- La **Șofer**, selectați persoana care conduce acum vehiculul.

![Partea de sus a fișei, cu numărul de înmatriculare, modelul, eticheta și șoferul](images/fve_02_date_generale.png)

Pentru o schimbare viitoare, completați **Șofer Viitor** și **Disponibil de la**.

## 3. Completați datele vehiculului

- **Data comenzii** și **Data înregistrării**;
- **Numărul de șasiu** (VIN) și **Ultimul kilometraj**, în km sau mile;
- **Manager Parc Auto** și **Locație**.

Completați **Dată anulare** când numărul de înmatriculare este anulat sau vehiculul iese din flotă.

- Salvați cu pictograma în formă de nor, de lângă titlu.

![Datele vehiculului: șasiu, kilometraj, manager, locație și pictograma de salvare](images/fve_03_vehicul.png)

## 4. Verificați fila Model

- Deschideți fila **Model**.
- Verificați datele preluate de la model și completați culoarea sau cârligul de remorcă.

![Fila Model cu datele tehnice preluate](images/fve_04_model.png)

## Rezultatul

Vehiculul apare în prima etapă, **Cerere nouă**. Mutați-l în altă etapă din bara de etape de pe fișă.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Modelul nu există. | Scrieți numele în **Model** și alegeți **Creează și editează...**. |
| Șoferul viitor preia vehiculul. | Apăsați **Aplică șofer nou**. Odoo păstrează istoricul în **Istorie Șoferi**. |
| Introduceți un kilometraj mai mic decât cel anterior. | Odoo refuză valoarea. Verificați cifra. |
| Vedeți fila **Informații fiscale**. | Apare numai cu anumite funcții de contabilitate. Stabiliți completarea cu contabilul. |

**Proces:** FLT003
