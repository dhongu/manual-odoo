# Urmărirea cursei și corectarea rezultatelor

Acest articol descrie cum urmăriți din birou o cursă plecată, cum înregistrați rezultatele când șoferul nu le poate trimite și cum corectați o greșeală.

## Înainte de a începe

- Cursa este în starea **Pe drum** sau **Finalizată**.
- Aveți rolul **Birou distribuție**. Fără el, vedeți cursa, dar nu puteți corecta o stare.

## 1. Urmăriți opririle

- Deschideți **Inventar → Operații → Planificare curse → Curse**, apoi cursa.
- Deschideți pagina **Opriri**.

Pentru fiecare oprire vedeți rezultatul, ora, cine a primit marfa, motivele și returul.

![Opririle unei curse, cu numele primitorului, motivul de refuz și returul încadrate](images/sofer_08_birou.png)

Din meniul de coloane puteți afișa **Nota șoferului** și **Poziție**. Linkul **Hartă** deschide locul predării.

Pozele și semnătura sunt pe fiecare livrare, în discuția documentului. Documentul de livrare semnat apare după câteva minute.

## 2. Verificați ce s-a colectat

- Deschideți pagina **Colectate**.

![Pagina Colectate, cu cantitatea permisă și cea colectată](images/colect_04_birou.png)

Rândurile gri arată ce a rămas la client.

## 3. Tratați refuzurile

La refuzul unei livrări întregi, persoana desemnată primește o activitate pe cursă.

- Citiți motivul și nota șoferului.
- Stabiliți cu clientul dacă reprogramați livrarea sau anulați vânzarea.
- După ce depozitul verifică marfa, decideți în contabilitate dacă emiteți o factură storno.

Odoo pregătește un retur pentru marfa refuzată, dar stocul crește abia după verificarea din depozit. Factura storno nu se creează automat.

## 4. Înregistrați rezultatele din birou

Folosiți acest pas dacă șoferul nu are telefonul sau semnal. Butoanele apar pentru rolurile **Birou distribuție** și **Planificator**.

- În pagina **Opriri**, apăsați **Descărcată** pe rândul opririi.
- Apăsați **Aprobă**, dacă clientul a primit marfa, sau **Refuză**, dacă a refuzat-o.

![Cursa pe drum, cu butoanele opririi încadrate](images/base_14_cursa_pe_drum.png)

Butonul se aplică tuturor livrărilor opririi. Rezultatele înregistrate astfel nu au poză, semnătură sau marfă colectată.

:::{important}
Nu închideți o oprire pe care șoferul o completează. Formularul lui nu se mai salvează, iar telefonul afișează un mesaj.
:::

## 5. Corectați un rezultat

Doar rolul **Birou distribuție** poate face acest pas.

- Deschideți livrarea și apăsați **Resetează starea**.
- Confirmați.

![Livrarea aprobată, cu butonul Resetează starea încadrat](images/base_16_resetare_stare.png)

Odoo face următoarele:

- duce livrarea, împreună cu tot lotul ei, la starea anterioară;
- șterge datele predării și anulează retururile nevalidate create de șofer;
- redeschide cursa, dacă era finalizată.

Retururile pregătite de birou nu se anulează. Ele așteaptă din nou răspunsul șoferului. După resetare, șoferul deschide oprirea și o completează din nou.

:::{important}
Resetați starea înainte ca depozitul să valideze verificarea retururilor. După aceea, corectați cantitățile printr-un transfer de stoc.
:::

## Rezultat

După ultima oprire închisă, cursa devine **Finalizată**. Dacă s-a întors ceva cu camionul, apare butonul **Verificare retururi**.

![Cursa finalizată, cu opririle și rezultatele lor](images/base_15_cursa_finalizata.png)

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „Nu sunt în camion: …” | Livrările au rămas în depozit. După finalizare, mutați-le în altă cursă. |
| „…: nicio livrare nu poate trece în starea … din starea ei actuală.” | Rezultatul s-a schimbat din alt ecran. Reîncărcați pagina. |
| „Doar biroul de distribuție poate reseta starea unei livrări.” | Cereți rolul **Birou distribuție** sau rugați un coleg din birou. |
| „Marfa refuzată este deja înapoi în stoc cu …, deci starea nu se mai poate reseta.” | Corectați printr-un transfer nou. |
| „Marfa colectată este deja înapoi în stoc cu …, deci starea nu se mai poate reseta.” | Corectați printr-un transfer nou. |
| „Depozitul a verificat retururile din …, deci starea nu se mai poate reseta.” | Corectați printr-un transfer nou. |
| „… nu poate fi mutată: a plecat deja cu ….” | Livrarea a fost transportată. Pentru marfa refuzată folosiți returul. |
| Clientul a refuzat o singură livrare din mai multe | Șoferul scrie toate cantitățile ei la **Refuză o parte din marfă**. Livrarea devine **Refuzată**, iar oprirea **Refuzată parțial**. |
| Documentul semnat nu apare | Citiți discuția livrării. Semnătura este salvată, iar documentul se poate tipări de pe livrare. |

**Proces:** DS006
