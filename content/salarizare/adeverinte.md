# Adeverințe salariale

Odoo pregătește adeverința din fluturașii validați sau plătiți, deci nu copiați sumele de mână. Adeverința primește număr, două semnături și un PDF.

## Înainte de a începe

- Aveți drepturi de utilizator în Stat de plată.
- Fluturașii lunilor adeverite sunt validați sau plătiți.
- Compania are completate denumirea, adresa și CUI-ul.

Eliberați adeverința când o cere salariatul sau fostul salariat.

## Alegeți tipul adeverinței

| Tip | Ce cuprinde | Luni |
|---|---|---|
| Venit | venit brut, contribuții, impozit, venit net | 6, se poate schimba |
| Bază de calcul pentru concediul medical | zile de stagiu și venituri | ultimele 12, fix |
| Asigurat (sănătate) | CASS reținută pe luni | 6, se poate schimba |
| Șomaj | formularul oficial din Normele Legii 76/2002 | cel mult 12, cu stagiu |
| Concediu pentru creșterea copilului | formularul oficial Anexa 2 | 24, plus luna nașterii |

Odoo numără lunile încheiate dinaintea datei emiterii. La șomaj și la creșterea copilului, reperul este încetarea contractului, respectiv luna nașterii.

## Creați adeverința

- Deschideți **Stat de plată → Angajați → Adeverințe salariale (RO)**.
- Apăsați **Nou**.

![Lista adeverințelor, cu butonul Nou încadrat](images/adv_lista.png)

- Alegeți **Angajat** și **Tip adeverință**.
- Verificați **Luni** și **Data emiterii**.
- La **Se eliberează pentru**, scrieți destinatarul. Textul lui apare în adeverință.
- Completați **Primul semnatar** și **Al doilea semnatar**, cu funcțiile lor.

![Formularul adeverinței de venit, cu angajatul, tipul, lunile, data, destinatarul și semnatarii încadrați](images/adv_formular.png)

Fila **Text** se completează singură din fișa angajatului.

:::{warning}
Dacă schimbați un câmp din formular, Odoo rescrie textul și pierdeți modificările voastre. Completați întâi câmpurile și editați textul la sfârșit.
:::

## Verificați datele

- Deschideți fila **Date** și verificați tabelul, lună cu lună.
- Citiți avertismentul galben, dacă apare. El arată că lipsesc luni.

![Fila Date a adeverinței de venit, cu tabelul și butonul Emite încadrate](images/adv_date.png)

:::{important}
Tabelul unei ciorne nu se actualizează când validați un fluturaș. Schimbați **Luni** sau **Data emiterii**, apoi reveniți la valoarea dorită.
:::

La adeverința de venit, venitul net este brutul minus CAS, CASS și impozit. Tichetele de masă, popririle și indemnizațiile medicale au coloane separate, când există.

## Emiteți și tipăriți

- Apăsați **Emite**. Adeverința primește un număr de forma ADV/an/număr și trece în starea **Emisă**.
- Deschideți fișierul din câmpul **PDF** sau apăsați **Tipărește**.

![Adeverința emisă, cu PDF-ul și butoanele Tipărește și Anulează încadrate](images/adv_emisa.png)

PDF-ul rămâne atașat și pe fișa angajatului. Tipăriți-l și semnați-l.

![Adeverința de venit tipărită](images/adv_pdf_venit.png)

O adeverință emisă nu se mai modifică și nu se șterge.

Pentru o corectură:

- Apăsați **Anulează** pe adeverința greșită.
- Apăsați **Nou** și creați altă adeverință.

:::{important}
Nu refolosiți adeverința anulată prin **Setează ca ciornă**. Ea păstrează textul și tabelul vechi, iar formularele oficiale păstrează și numărul vechi.
:::

## Baza pentru concediul medical

:::{important}
Aceasta nu este adeverința cerută de medic. Medicul cere modelul din Anexa nr. 7 la Normele OUG 158/2005. Odoo nu îl generează prin acest tip.
:::

Adeverința cuprinde cele 12 luni dinaintea lunii emiterii. Venitul realizat este baza contribuției asiguratorii pentru muncă, fără suma neimpozabilă. La ea se adaugă indemnizațiile de concediu medical plătite din FNUASS.

Noul angajator calculează baza din ultimele 6 luni ale stagiului, la data concediului.

Această adeverință are mereu 12 luni. O lună fără fluturaș în Odoo apare cu celule goale și o observație. Această situație este frecventă pentru lunile dinaintea pornirii salarizării în Odoo.

![Fila Date a bazei pentru concediul medical, cu avertismentul și tabelul încadrate](images/adv_date_cm.png)

- Completați lunile goale în fila **Text**, din statele de plată vechi.
- Verificați al doilea tabel, cu concediile medicale, dacă apare.

Media zilnică din fila **Date** este doar informativă și nu se tipărește. Concediile de la un alt angajator nu apar.

![Adeverința tipărită pentru baza concediului medical](images/adv_pdf_baza_cm.png)

## Adeverința de asigurat

Ea arată CASS reținută pe luni. Nu atestă calitatea de asigurat, pe care o stabilește casa de asigurări.

## Șomaj și creșterea copilului

Aceste două tipuri urmează formularele oficiale. Antetul și semnăturile fac parte din text. Formularul pentru creșterea copilului are o singură semnătură, a reprezentantului legal.

La șomaj, formularul este Anexa nr. 26 la Normele Legii 76/2002. În antet apare și ca Anexa nr. 7.

Eliberați adeverința de șomaj la încetarea contractului; este obligatorie. Neeliberarea se sancționează cu amendă. Data emiterii trebuie să fie ulterioară datei încetării.

- Pentru șomaj, completați în fișa angajatului actul de identitate, iar în contract numărul și temeiul încetării.
- Pentru creșterea copilului, completați **Data nașterii copilului** și câmpurile din **Secțiunea I (Anexa 2)**.
- Comparați adeverința cu modelul cerut acum de instituție (AJOFM sau AJPIS).
- Bifați **Model verificat**, apoi apăsați **Emite**. Fără bifă, Odoo refuză emiterea.

![Adeverința de șomaj, cu avertismentul, bifa Model verificat și butonul Emite încadrate](images/adv_somaj.png)

La șomaj, tabelul cuprinde cel mult 12 luni cu venit, din ultimele 24, de la cea mai nouă. Dacă există D112 validată sau exportată pentru o lună, sumele vin din ea. Fără D112 în Odoo, comparați sumele cu declarația depusă la ANAF.

- Completați în fila **Text** numărul de înregistrare al declarației D112. Odoo lasă coloana goală.

![Începutul adeverinței de șomaj tipărite, formularul de șomaj](images/adv_pdf_somaj.png)

## Probleme frecvente

| Ce vedeți | Ce faceți |
|---|---|
| Nu există fluturași validați de adeverit | Validați fluturașii sau schimbați perioada. |
| Doar unele luni au venit | Validați fluturașii lipsă sau completați lunile în text. |
| Confirmați că ați verificat textul și coloanele | Bifați **Model verificat** după comparare. |
| Data nașterii copilului este obligatorie | Completați data. |

Dacă banca sau casa de asigurări cere modelul propriu, folosiți modelul lor.

## Vezi și

- [Declarația 112](declaratia-112.md)
- [Statul de plată și plata salariilor](stat-si-plata.md)
