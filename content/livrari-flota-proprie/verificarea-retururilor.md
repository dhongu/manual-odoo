# Verificarea retururilor în depozit

Camionul s-a întors cu cărucioare, ambalaje și marfă refuzată. Acest articol descrie cum comparați ce a înregistrat șoferul cu ce este în camion și cum puneți marfa înapoi în stoc.

**Stocul și soldul clientului se schimbă doar la validarea verificării.** Până atunci, tot ce a colectat șoferul este „pe drum”.

## Înainte de a începe

- Toate opririle cursei sunt închise, iar cursa este **Finalizată**.
- Aveți rolul **Verificare depozit**. Fără el, vedeți verificările, dar nu le puteți modifica sau valida.

## 1. Deschideți verificarea

- Deschideți **Inventar → Operații → Planificare curse → Verificări retururi**.
- Selectați cursa camionului.

Ajungeți în același loc și din butonul **Verificare retururi** al cursei. Dacă nu s-a întors nimic, verificarea nu există.

![Verificarea unei curse, înainte de numărare, cu Găsit 0 pe toate rândurile](images/verif_01_de_verificat.png)

Coloana **Sursă** arată de unde vine rândul:

| Sursă | Ce este |
|---|---|
| **Colectate** | cărucioarele și ambalajele luate de șofer |
| **Refuzat** | marfa refuzată de client, parțial sau total |
| **Retur pregătit** | returul stabilit de birou și luat de șofer |
| **Neraportat** | marfa adăugată de depozit, pe care șoferul nu a înregistrat-o |

## 2. Numărați marfa

**Găsit** pornește de la 0, ca marfa să fie numărată cu adevărat.

- Scrieți în **Găsit** cantitatea din camion. La cărucior scrieți 1.
- Dacă marfa nu s-a întors, lăsați 0 și bifați dumneavoastră **Numărat**.

Bifa **Numărat** se pune singură doar când scrieți o cantitate.

:::{important}
Bifați **Numărat** la marfa lipsă înainte de pasul 3. Altfel, **Restul ca la șofer** o completează cu cantitatea șoferului, ca și cum s-ar fi întors.
:::

## 3. Completați rândurile corecte

- Pentru un rând care corespunde, apăsați **Ca la șofer**.
- Pentru toate rândurile nenumărate, apăsați **Restul ca la șofer**.

Al doilea buton nu modifică rândurile cu **Numărat** bifat.

## 4. Adăugați marfa nelistată

- Adăugați un rând și selectați oprirea și produsul.
- La cărucior, selectați și numărul de serie.
- Scrieți cantitatea în **Găsit**.

## 5. Explicați diferențele

- Citiți coloana **Diferență**. Rândurile cu minus sunt roșii.
- Scrieți explicația în **Notă**.

![Diferențe la un cărucior și la lăzi și un cărucior adăugat ca neraportat](images/verif_02_diferente.png)

## 6. Validați

- Apăsați **Validează**. Dacă există diferențe, citiți mesajul și confirmați.

![Verificarea validată, cu diferențele, data și utilizatorul](images/verif_03_verificat.png)

Odoo validează toate retururile cursei, cu cantitățile găsite:

- marfa și cărucioarele găsite sunt din nou în stoc;
- căruciorul negăsit rămâne în evidență la client;
- soldul de ambalaje al clientului scade cu cantitatea găsită;
- pentru marfa lipsă nu rămâne niciun retur deschis.

Diferențele apar și în mesajele cursei, unde le vede biroul.

![Cursa finalizată, cu butonul Verificare retururi în starea Verificat](images/verif_04_cursa.png)

:::{warning}
După validare, verificarea nu se mai modifică, iar livrările nu se mai pot reseta.
:::

## 7. Comparați cursele între ele

Auditul arată diferențele din toate verificările validate. Îl deschid biroul de distribuție și persoanele care verifică retururile.

- Deschideți **Inventar → Operații → Planificare curse → Auditul retururilor**.
- Pentru marfa care nu s-a întors, aplicați filtrul **Lipsă**.
- Pentru toată marfa verificată, scoateți filtrul **Cu diferențe**.
- Pentru totaluri, grupați după șofer, client sau produs, ori deschideți tabelul pivot.

![Auditul retururilor, cu diferențele unei curse, șoferul, clientul și nota](images/verif_05_audit.png)

Un rând roșu este marfă lipsă. Un rând galben este marfă găsită în plus.

## Ce vede clientul pe aviz

Lăzile și tăvile luate de șofer apar pe aviz în coloana **Preluat, în verificare**. Ele rămân în soldul clientului până la validarea verificării.

![Avizul unei livrări, cu lăzile, tăvile și cărucioarele preluate, în verificare](images/verif_06_aviz.png)

După validare, avizul acestei livrări nu se schimbă: arată ce a semnat clientul. Diferențele se văd în sold și în audit.

## Produse cu număr de lot sau de serie

Dacă un client a refuzat doar o parte dintr-un produs urmărit pe lot sau serie, Odoo nu știe ce numere s-au întors. Returul acestui produs se validează separat.

- Apăsați **Validează**. Mesajul numește produsul și returul.
- Deschideți returul, selectați numerele de serie sau loturile și validați-l acolo.
- Reveniți la verificare și validați restul.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „Cursa nu este finalizată…” | Închideți toate opririle, apoi verificați. |
| „Retururile s-au schimbat de când ați deschis pagina…” | Apăsați **Reîmprospătează**. Ce ați numărat rămâne. |
| „…: s-au livrat doar …, deci pe acest retur nu se pot întoarce mai multe.” | Verificați produsul și cantitatea. |
| „… este deja în această verificare.” | Folosiți rândul existent al căruciorului. |
| „… nu este un număr de serie al acestui produs.” | Selectați produsul și numărul potrivite. |
| „…: scrieți cantitatea găsită sau ștergeți linia.” | Completați **Găsit** sau ștergeți rândul adăugat de dumneavoastră. |
| „…: un număr de serie se găsește o singură dată sau deloc.” | Scrieți 1 sau 0. |
| „Ce a înregistrat șoferul nu se poate șterge. Scrieți 0 dacă nu s-a întors.” | Lăsați rândul, cu **Găsit** 0 și **Numărat** bifat. |
| „Verificarea este validată, deci nu se mai poate modifica.” | Corectați printr-un transfer de stoc. |
| Butoanele de numărare și **Validează** lipsesc | Cereți administratorului rolul **Verificare depozit**. |
| Căruciorul lipsă este găsit mai târziu | Creați un retur din livrarea cu care a plecat căruciorul și validați-l. |

**Proces:** DS008
