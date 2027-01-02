# Confirmări de sold: trimitere și răspunsuri

Trimiteți extrasele dintr-o campanie și urmăriți cine a răspuns. Campania o creați ca în [Confirmarea soldurilor cu partenerii](confirmarea-soldurilor-cu-partenerii-extras-de-cont.md).

## Înainte de a începe

- Campania este în starea **Generat** și ați verificat PDF-urile.
- Trimiterea de e-mail din Odoo este configurată.

## 1. Trimiteți extrasele

:::{warning}
E-mailurile pleacă imediat către parteneri. Trimiterea nu poate fi anulată.
:::

- Apăsați **Trimite email-urile**.

Liniile cu adresă trec în **Trimis** și primesc **Data trimiterii**. Când toți partenerii cu e-mail au primit extrasul, campania trece în **Finalizat**. Starea nu înseamnă că au răspuns. Mesajul cu PDF-ul rămâne în istoricul partenerului.

![Campania trimisă, cu butonul Răspunsuri de verificat, butonul de trimitere și liniile](images/csp_06_trimise.png)

- Pentru o linie **Fără email**, completați adresa pe fișă și apăsați din nou **Trimite email-urile**. Liniile deja trimise nu se retrimit.
- Sau descărcați PDF-ul și trimiteți-l prin poștă sau curier.
- Pentru o linie **Eroare**, verificați adresa și trimiteți din nou. Dacă eroarea rămâne, cereți ajutorul administratorului.

## 2. Marcați răspunsurile

Liniile trimise sunt în **Așteaptă răspuns**. Dacă primirea e-mailurilor este configurată, un răspuns trece linia în **Răspuns primit**. Dacă partenerul trimite un e-mail nou, marcați linia manual. **Răspunsuri de verificat** arată câte linii așteaptă citirea.

- Deschideți **Contabilitate → Clienți → Răspunsuri la confirmările de sold**.
- Citiți răspunsul cu butonul de mesaje de la capătul liniei.
- Apăsați bifa pentru **Confirmat** sau X pentru **Neconfirmat**.
- Pentru extrasele trimise în afara Odoo, butoanele nu apar. Păstrați răspunsul scris.
- Păstrați răspunsul semnat la documentele inventarierii. Bifa din Odoo nu îl înlocuiește. Păstrați și extrasul trimis, cu dovada trimiterii.

Dacă partenerul nu răspunde, soldul nu este confirmat. Reveniți cu o solicitare sau faceți un punctaj scris cu partenerul. Stabiliți cu contabilul ce documente păstrați.

## 3. Notați diferențele

Pentru un răspuns **Neconfirmat**, completați direct în listă:

- **Soldul partenerului**, din răspunsul lui;
- **Observații răspuns**, adică motivul diferenței.

![Lista răspunsurilor, cu răspunsul Neconfirmat, soldul partenerului, diferența și butoanele](images/csp_07_raspunsuri.png)

Odoo calculează **Diferență**. În exemplu: 3.614 lei minus 3.500 lei înseamnă 114 lei. După ce aflați cauza, corectați înregistrările sau cereți partenerului să le corecteze pe ale lui.

:::{important}
La **Neconfirmat**, completați **Soldul partenerului**. Dacă rămâne gol, diferența se calculează față de zero.
:::

Câmpul este în lei. Pentru un sold în valută, comparați valuta de pe extras și scrieți diferența în **Observații răspuns**.

Lista are filtrele **Așteaptă răspuns**, **Răspuns primit**, **Confirmat** și **Neconfirmat**. Grupați după **Campanie** sau **Răspuns**.

**Proces:** CB030
