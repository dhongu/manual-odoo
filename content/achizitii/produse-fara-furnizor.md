# Produse fără furnizor

Odoo creează cererea de ofertă pentru furnizorul de pe fișa produsului. Dacă produsul nu are furnizor, aprovizionarea se oprește, iar mesajul apare în locuri diferite, după modul în care cumpărați.

## Înainte de a începe

- Produsul are bifa **Achiziții** și este urmărit în stoc.
- Aveți dreptul să modificați fișele de produs. Dacă nu, cereți completarea furnizorului de la responsabilul de achiziții.

## 1. Recunoașteți mesajul

**La confirmarea ofertei**, pentru produsele cu ruta **Reaprovizionare la comandă (MTO)**, Odoo afișează mesajul „Nu a fost găsită nicio regulă care să se reumple”. Oferta rămâne neconfirmată, iar mesajul numește produsul.

![Mesajul de la confirmarea ofertei, cu numele produsului fără furnizor](images/frz_01_mesaj.png)

**În lista de reaprovizionare**, produsele cumpărate pentru stoc au un triunghi de avertizare pe linie. În acest caz, comanda de vânzare se confirmă fără mesaj, deci verificați lista în fiecare zi.

- Deschideți **Inventar → Operații → Aprovizionare → Reaprovizionare**.

![Lista de reaprovizionare, cu avertizare la produsul fără furnizor](images/frz_02_reaprov.png)

Dacă apăsați **Comandă** pe o astfel de linie, Odoo afișează același mesaj și butonul **Modifică produsul**.

![Avertismentul din reaprovizionare, cu butonul Modifică produsul](images/frz_03_avertisment.png)

## 2. Completați furnizorul

- Deschideți fișa produsului, pagina **Achiziții**, unde se află lista furnizorilor.
- Apăsați **Adaugă o linie** și selectați furnizorul.
- Completați pe aceeași linie ① **Preț unitar** și **Termen livrare**, apoi salvați.

![Fișa produsului, cu furnizorul, prețul și termenul de livrare](images/frz_04_furnizor.png)

Dacă adăugați mai mulți furnizori, Odoo îl propune de regulă pe primul din listă care se potrivește cu produsul, cantitatea și perioada.

## 3. Reluați operația

- Pentru o ofertă, apăsați din nou **Confirmă**, iar cererea de ofertă apare la butonul inteligent **Achiziții** ①.
- Pentru stoc, întoarceți-vă în lista de reaprovizionare și apăsați **Comandă**. Odoo creează cererea de ofertă.

![Comanda confirmată după completarea furnizorului, cu butonul Achiziții](images/frz_05_confirmata.png)

- Verificați cererea înainte de a o trimite, mai ales prețul, deoarece ați introdus furnizorul recent.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mesajul apare, deși produsul are furnizor. | Verificați bifa **Achiziții**, perioada de valabilitate a prețului și compania de pe linia furnizorului. |
| Clientul așteaptă confirmarea, dar nu știți încă furnizorul. | Afișați coloana **Rute** pe liniile ofertei și scoateți ruta MTO, dacă este selectată acolo. Dacă ruta este pe fișa produsului, debifați-o acolo. Confirmați oferta, apoi comandați manual produsul. |
| Aveți multe produse fără furnizor. | Importați furnizorii și prețurile dintr-un fișier. Vedeți [Import prețuri de furnizor](import-preturi-de-furnizor-pe-produse.md). |
| Produsul se fabrică, nu se cumpără. | Nu are nevoie de furnizor, ci de o fișă tehnologică. |

## Articole conexe

- [Aprovizionare la comandă (MTO)](aprovizionare-la-comanda-mto.md)
- [Instrumente de reaprovizionare](../inventar/instrumente-de-reaprovizionare.md)

**Proces:** AC013
