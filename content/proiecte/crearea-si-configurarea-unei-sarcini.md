# Crearea și configurarea unei sarcini

O sarcină este o lucrare dintr-un proiect, cu responsabil, termen și stare. O creați din tabla proiectului și o completați din formularul ei.

## Înainte de a începe

- Proiectul are etape. Vedeți articolul [Crearea și editarea etapelor sarcinii](crearea-si-editarea-etapelor-sarcinii.md).
- Persoanele pe care le alocați sunt utilizatori în Odoo.

Sarcinile se pot crea și automat, din e-mailuri sau din formulare de pe site, dacă aceste funcții sunt configurate.

## 1. Deschideți proiectul

- Deschideți **Proiect → Proiecte**.
- Apăsați pe cardul proiectului.

## 2. Adăugați sarcina

- În coloana etapei, apăsați **+** (1).
- Completați **Nume sarcină** (2).
- La **Alocați**, selectați persoana (3).
- Apăsați **Adaugă** (4).

![Adăugarea rapidă a unei sarcini în coloana De făcut, cu numele, persoana alocată și butonul Adaugă](images/sar_01_adaugare_rapida.png)

În **Nume sarcină** puteți scrie și prescurtări: **#etichetă**, **@utilizator**, **30h** pentru timp și **!** pentru prioritate.

## 3. Completați formularul

- Apăsați pe cardul sarcinii.
- Verificați **Alocați** (1) și selectați **Etichete** (2).
- Completați **Termen limita** (3) și **Timp Alocat** (4).
- Apăsați pe stele pentru prioritate (5).
- Scrieți detaliile pe pagina **Descriere** (6).
- Salvați.

![Formularul sarcinii, cu persoana alocată, eticheta, termenul, timpul alocat, prioritatea și descrierea](images/sar_02_formular_sarcina.png)

Stelele au trei trepte: **Prioritate medie**, **Prioritate ridicată** și **Urgent**. Dacă în calendarul termenului adăugați și o dată de început, eticheta câmpului devine **Dată planificată**.

| Câmp | Ce arată |
|---|---|
| **Proiect** | Proiectul din care face parte sarcina |
| **Client** | Persoana sau firma pentru care lucrați |
| **Linie comandă de vânzare** | Linia de vânzare pentru sarcinile facturabile |

## 4. Urmăriți starea sarcinii

Etapa este coloana de pe tablă, iar starea arată situația lucrării în acea etapă.

- Apăsați pe butonul stării, de exemplu **În desfășurare**.
- Selectați **Modificări solicitate**, **Aprobat(a)**, **Anulat** sau **Efectuat**.

![Lista stărilor unei sarcini, deschisă din butonul În desfășurare](images/sar_03_stare_sarcina.png)

Sarcinile cu starea **Efectuat** sau **Anulat** sunt închise. Tabla proiectului le ascunde prin filtrul **Afișare** din bara de căutare, care păstrează doar sarcinile deschise.

## 5. Înregistrați timpul lucrat

- Deschideți pagina **Fișe de pontaj** (1).
- Apăsați **Adăugă o linie** (2).
- Completați data, angajatul, descrierea și **Timp consumat**. Salvați.

![Pagina Fișe de pontaj a sarcinii, cu o linie de trei ore și butonul de adăugare](images/sar_04_pontaj_sarcina.png)

Odoo calculează **Timp rămas** din timpul alocat minus timpul consumat. Pagina apare numai dacă aplicația **Fișe de pontaj** este instalată.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Vreți toate câmpurile de la început | În adăugarea rapidă apăsați **Editare**. |
| Renunțați la adăugarea rapidă | Apăsați pictograma coșului. |
| Nu vedeți o sarcină închisă | Ștergeți filtrul **Afișare** din bara de căutare. |

Documentația Odoo: [Crearea sarcinilor](https://www.odoo.com/documentation/20.0/ro/applications/services/project/tasks/task_creation.html).

**Proces:** PT003
