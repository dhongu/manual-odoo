# Configurarea metodelor de plată

Metodele de plată arată cum încasează și cum plătește firma: numerar, transfer bancar, card sau alt instrument. Ele se stabilesc pe fiecare jurnal de bancă sau de casă, separat pentru încasări și pentru plăți.

## Înainte de a începe

- Jurnalele de bancă și de casă sunt create (vedeți [Configurarea jurnalelor](jurnale-contabile.md)).
- Contabilul a stabilit conturile pentru sumele în curs de încasare și de plată, dacă firma le folosește.
- Aveți dreptul **Administrator** în aplicația **Contabilitate**.

## 1. Stabiliți metodele de încasare

- Deschideți **Contabilitate → Configurare → Contabilitate → Jurnale** și alegeți jurnalul băncii sau al casei.
- Deschideți pagina **Plăți de Primit** ①. Lista arată metodele disponibile ② la încasarea facturilor.
- Apăsați **Adăugă o linie**, alegeți metoda și scrieți la **Nume** denumirea pe care o va vedea operatorul.
- Ștergeți metodele pe care firma nu le folosește, pentru ca operatorul să aleagă mai ușor.

![Pagina Plăți de Primit a jurnalului de bancă, cu metodele de încasare](images/mpl_01_primit.png)

## 2. Stabiliți metodele de plată către furnizori

- Deschideți pagina **Plăți Efectuate** ① a aceluiași jurnal, unde se află metodele folosite la plata facturilor primite.
- Adăugați metodele folosite. **Plată manuală** înseamnă că faceți plata în aplicația băncii și o notați în Odoo.
- Păstrați **ISO20022** dacă generați din Odoo fișierul de plăți pentru bancă.

![Pagina Plăți Efectuate a jurnalului de bancă, cu metodele pentru furnizori](images/mpl_02_efectuate.png)

## 3. Alegeți conturile intermediare

Între momentul plății și apariția ei în extras pot trece câteva zile, iar contul intermediar ține sumele aflate pe drum.

- Dacă vreți ca plata să se înregistreze imediat, completați **Conturi de încasări restante** și **Conturi de plăți restante**.
- Dacă lăsați contul necompletat, plata nu creează notă contabilă. Factura trece în starea **În plată**, iar nota apare la reconcilierea extrasului.

La casă, încasarea trebuie să apară în registrul de casă în aceeași zi, deci cereți contabilului contul potrivit.

Alegerea o face contabilul, aceeași pentru toate metodele unui jurnal, deoarece o schimbare în timpul anului îngreunează verificarea soldurilor.

## 4. Verificați metoda pe o factură

- Deschideți o factură confirmată și apăsați **Plătește**.
- Alegeți jurnalul ① și verificați că la **Metoda de plată** ② apar denumirile stabilite de dumneavoastră.
- Apăsați **Abandonează** dacă faceți doar o probă, ca să nu înregistrați o plată care nu există.

![Fereastra Plătește cu jurnalul și metoda de plată](images/mpl_03_plata.png)

## 5. Activați plățile online

Plățile online folosesc un furnizor de plată, de exemplu un procesator de carduri. Ele apar în magazinul online și pe facturile trimise clienților.

- Deschideți **Contabilitate → Configurare → Plăți online** și alegeți furnizorul. Dacă pe cardul lui apare **Instalează**, cereți echipei de implementare să îl instaleze.
- Completați datele primite de la furnizor și alegeți jurnalul în care ajung banii.
- Păstrați furnizorul în modul de test până când o plată de probă trece fără erori.
- Pe fișa furnizorului, verificați instrumentele acceptate, de exemplu cardul.

Datele de acces ale furnizorului sunt confidențiale, deci nu le trimiteți pe e-mail și nu le scrieți în notele documentelor.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Metoda nu apare în fereastra **Plătește** | Verificați că ați ales jurnalul potrivit și că metoda este pe pagina corectă: încasări sau plăți. |
| Factura rămâne în starea **În plată** | Extrasul nu a fost reconciliat. Vedeți [Reconcilieri extrase](reconcilieri-extrase-standard-odoo.md). |
| Încasați sau plătiți în numerar | Respectați plafoanele legale, diferite pentru firme și pentru persoane fizice. Contabilul vă spune limitele în vigoare. |
| Plătiți sau încasați cu cec sau bilet la ordin | Vedeți [Instrumente de plată](instrumente-de-plata-cecuri-bilete-la-ordin-si-cambii.md). |

## Articole conexe

- [Urmărire plăți facturi scadente](urmarire-plati-facturi-scadente.md)
- [Registrul de casă](../casierie/01-registrul-de-casa.md)

**Proces:** PB004
