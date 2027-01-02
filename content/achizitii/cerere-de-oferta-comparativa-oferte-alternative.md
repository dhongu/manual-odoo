# Cerere de ofertă comparativă (oferte alternative)

Trimiteți aceeași cerere mai multor furnizori, comparați ofertele într-un tabel și confirmați pe cea potrivită. În Odoo, cererile pentru furnizori diferiți se leagă între ele ca **alternative**.

## Înainte de a începe

- Deschideți **Achiziții → Configurare → Setări** și bifați **Alternativă achiziție**. Se face o singură dată.
- Furnizorii există în **Contacte**.

Setarea **Acorduri achiziție** este altceva: ea servește la comenzi cadru.

![Setarea Alternativă achiziție în configurarea aplicației Achiziții](images/ac010_01_setare.png)

## 1. Creați prima cerere de ofertă

- Deschideți **Achiziții → Comenzi → Cereri de ofertă** și apăsați **Nou(ă)**.
- Selectați primul furnizor și adăugați produsele cu cantitățile dorite.
- Lăsați **Preț unitar** 0, dacă așteptați prețul de la furnizor. Salvați.

## 2. Creați alternativele

- Deschideți pagina **Alternative** și apăsați **Creează alternativă**.
- Selectați ceilalți furnizori în câmpul **Furnizor**. Puteți alege mai mulți.
- Bifați **Copiază produse**, ca să preluați aceleași linii.
- Apăsați **Creează alternativă**.

![Fereastra Creează alternativă cu doi furnizori](images/ac010_02_creeaza_alternativa.png)

Odoo creează câte o cerere pentru fiecare furnizor. Toate sunt legate între ele.

## 3. Trimiteți cererile

- Deschideți fiecare cerere din pagina **Alternative**.
- Apăsați **Trimiteți CdO** și apoi **Trimite**.

## 4. Înregistrați prețurile primite

- Pe fiecare cerere, completați **Preț unitar**.
- Dacă furnizorul propune altă dată, modificați **Sosirea așteptată**.

În pagina **Alternative** vedeți totalul și data fiecărei cereri.

![Pagina Alternative cu cele trei cereri și totalurile lor](images/ac010_03_pagina_alternative.png)

## 5. Comparați ofertele

- Apăsați **Comparați liniile de produse**.

Odoo grupează liniile pe produs. Cu verde apar cel mai mic preț unitar și total și cea mai apropiată dată de sosire. Cele trei pot fi la furnizori diferiți.

![Tabelul de comparare a liniilor, grupat pe produs](images/ac010_04_comparare.png)

## 6. Alegeți ofertele

- Apăsați **Alege** pe linia câștigătoare a fiecărui produs.

Odoo pune 0 la cantitatea acelui produs în celelalte cereri. Astfel puteți cumpăra un produs de la un furnizor și alt produs de la altul. Pentru a scoate o singură linie, apăsați **Golește**.

![Tabelul după alegere, cu liniile concurente la cantitate 0](images/ac010_05_alegere.png)

## 7. Confirmați comenzile

- Deschideți cererea câștigătoare și apăsați **Confirmă comanda**.

Odoo întreabă **Cum rămâne cu cererile alternative de cotații?**

![Fereastra cu întrebarea despre cererile alternative](images/ac010_06_intrebare_alternative.png)

- **Anulează alternative**: Odoo confirmă comanda și anulează celelalte cereri.
- **Păstrează alternative**: Odoo confirmă comanda și lasă celelalte cereri deschise.
- **Abandonează**: nu se confirmă nimic.

:::{warning}
Dacă ați ales produse de la mai mulți furnizori, apăsați **Păstrează alternative**. Altfel, Odoo anulează și cererea celuilalt furnizor ales.
:::

- Deschideți a doua cerere câștigătoare și apăsați **Confirmă comanda**.
- Apăsați **Anulează** pe cererile rămase fără produse alese.

De aici, recepția și factura urmează articolul [Achiziție integrală produse stocabile](achizitie-integrala-produse-stocabile.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Pagina **Alternative** nu apare. | Bifați **Alternativă achiziție** în setări. |
| Aveți deja o cerere pentru al doilea furnizor. | În pagina **Alternative**, apăsați **Legătură cu cererea de ofertă existentă**. |
| Comanda confirmată are linii cu cantitatea 0. | Sunt produsele cumpărate de la alt furnizor. Comanda nu le recepționează. |

**Proces:** AC010
