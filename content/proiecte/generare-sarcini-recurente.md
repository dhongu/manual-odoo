# Generare sarcini recurente

O sarcină recurentă se reface singură, la un interval ales: zile, săptămâni, luni sau ani. Folosiți-o pentru activități regulate, ca să nu le uitați.

## Înainte de a începe

- Proiectul are etape. Vedeți articolul [Crearea și editarea etapelor sarcinii](crearea-si-editarea-etapelor-sarcinii.md).

În exemplu, sarcina „Verificare extinctoare” se repetă în fiecare lună.

## 1. Activați sarcinile recurente pe proiect

- Deschideți **Proiect → Proiecte**.
- Pe cardul proiectului, apăsați **⋮** și apoi **Setări**.
- Deschideți pagina **Setări**.
- La **Management sarcină**, bifați **Sarcini recurente** și salvați.

![Setările proiectului, cu bifa Sarcini recurente încadrată](images/rec_01_activare.png)

## 2. Creați sarcina și stabiliți recurența

- Creați sarcina în proiect. Vedeți articolul [Crearea și configurarea unei sarcini](crearea-si-configurarea-unei-sarcini.md).
- Deschideți sarcina și completați **Termen limita** (1).
- Apăsați butonul cu săgeată de lângă termen (2).
- La **Repetă în fiecare**, introduceți numărul (3) și selectați unitatea (4).
- Selectați **Pentru totdeauna** sau **Până la** (5) și salvați.

![Sarcina Verificare extinctoare cu termenul, butonul de recurență și setarea de repetare lunară](images/rec_02_recurenta.png)

Dacă selectați **Până la**, completați și data de sfârșit. Butonul apare numai la sarcinile principale, nu la subsarcini.

## 3. Finalizați sarcina

Odoo creează următoarea sarcină când închideți sarcina curentă.

- Apăsați butonul stării (1).
- Selectați **Efectuat** (2).

![Meniul stării sarcinii, cu opțiunea Efectuat încadrată](images/rec_03_finalizare.png)

Starea **Anulat** închide și ea sarcina și declanșează următoarea apariție.

## 4. Verificați sarcina nouă

- Pe sarcina închisă, apăsați butonul **Sarcini recurente**.
- Deschideți sarcina deschisă din listă.

![Lista sarcinilor recurente, cu apariția închisă și cea nouă](images/rec_04_lista_recurente.png)

Sarcina nouă preia titlul, persoana alocată, etichetele și descrierea. Termenul se mută cu un interval (1), în exemplu la 15 februarie 2027. Butonul **Sarcini recurente** (2) arată câte apariții există.

![Sarcina nouă, cu termenul mutat cu o lună și butonul Sarcini recurente](images/rec_05_sarcina_noua.png)

Sarcina nouă pornește în prima etapă a proiectului, cu prioritatea cea mai mică.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Vreți să opriți recurența | Pe ultima sarcină deschisă, apăsați din nou butonul cu săgeată și salvați. |
| Nu vedeți butonul cu săgeată | Verificați bifa **Sarcini recurente** pe proiect. |
| Sarcina nouă nu apare | Verificați data de la **Până la**: după ea, Odoo nu mai creează sarcini. |

Documentația Odoo: [Sarcini recurente](https://www.odoo.com/documentation/20.0/ro/applications/services/project/tasks/recurring_tasks.html).

**Proces:** PT005
