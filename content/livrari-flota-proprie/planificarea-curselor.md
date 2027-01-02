# Planificarea curselor zilei

Acest articol descrie cum împărțiți livrările unei zile între camioane. Lucrați în principal în **Planificator**, un ecran cu câte o coloană pentru fiecare cursă.

## Înainte de a începe

- Zonele, tipul de operație și vehiculele sunt configurate. Vedeți [Configurarea curselor](configurarea-curselor.md).
- Comenzile de vânzare sunt confirmate, iar livrările au data planificată.
- Aveți rolul **Planificator**. Vedeți [Configurarea curselor, pasul 9](configurarea-curselor.md).

## 1. Verificați zona de pe ofertă

Agentul de vânzări face acest pas, înainte de confirmarea comenzii.

- Deschideți oferta, apoi pagina **Alte informații**.
- Verificați câmpul **Zonă de distribuție**. Odoo îl completează din adresa de livrare sau, dacă adresa nu are zonă, de pe client.
- Dacă doar această comandă pleacă pe altă rută, selectați altă zonă.

![Oferta, pagina Alte informații, cu câmpul Zonă de distribuție încadrat](images/base_04_zona_pe_comanda.png)

După confirmare, câmpul nu se mai modifică pe comandă. Schimbați zona pe livrare, în pagina **Informații suplimentare**.

## 2. Deschideți planificatorul

- Deschideți **Inventar → Operații → Planificare curse → Planificator**.
- Pentru altă zi, schimbați **Data planificării** în bara de căutare.

Ecranul se deschide pe următoarea zi lucrătoare. Coloana **Nealocate** conține livrările fără cursă. Celelalte coloane arată numărul cursei, zona și vehiculul.

![Planificatorul unei zile, cu coloana Nealocate și titlul unei curse încadrate](images/base_05_planificator_curse.png)

## 3. Mutați livrările între curse

- Trageți cardul livrării în coloana cursei potrivite.
- Dacă livrarea este într-un lot, se mută tot lotul.
- Pentru a scoate o livrare din cursă, trageți cardul în **Nealocate**.

O livrare scoasă de dumneavoastră nu mai este alocată automat. Decizia rămâne valabilă până când o puneți într-o cursă.

Cardurile pot avea o avertizare. Odoo o afișează doar pe cea mai importantă:

| Avertizare | Ce faceți |
|---|---|
| **Fără adresă** | Completați adresa de livrare pe transfer. Fără ea, livrarea nu intră într-o cursă. |
| **Client în două curse** | Mutați livrările clientului în aceeași cursă, dacă încap. |
| **Fără zonă** | Completați zona pe livrare. Pentru livrările viitoare, completați-o și pe client sau pe adresă. |

## 4. Rezolvați livrările nealocate

Lista arată livrările fără cursă din toate zilele.

- Deschideți **Inventar → Operații → Planificare curse → Livrări nealocate**.
- Bifați rândurile care merg împreună.
- Completați **Zonă de distribuție** sau **Cursă** pe unul dintre ele și confirmați.

![Lista livrărilor nealocate, cu coloanele Zonă de distribuție și Cursă încadrate](images/base_06_livrari_nealocate.png)

Valoarea se aplică tuturor rândurilor bifate.

## 5. Creați o cursă, dacă lipsește

- Deschideți **Inventar → Operații → Planificare curse → Curse** și apăsați **Nou(ă)**.
- Completați **Data plecării** și **Zonă**. Dacă aveți mai multe depozite, selectați și **Depozit**.
- Salvați.

Cursa apare în planificator, ca o coloană goală, în ziua aleasă.

## 6. Completați cursa

- În lista **Curse**, deschideți cursa.
- Selectați **Vehicul**. Odoo completează **Șofer**.
- Comparați **Cărucioare** cu **Capacitate în cărucioare**.

![Cursa în planificare, cu câmpul Vehicul și butonul Marchează pregătită încadrate](images/base_07_cursa_planificata.png)

Dacă numărul de cărucioare depășește capacitatea, apare o avertizare. Ea nu oprește cursa. Alegeți un vehicul mai mare sau mutați livrări în altă cursă.

Pagina **Opriri** are câte un rând pentru fiecare client și adresă. Doi clienți la aceeași adresă au două opriri, pentru că fiecare își primește marfa separat.

Pentru ordinea opririlor, vedeți [Ruta și harta cursei](ruta-si-harta-cursei.md).

## 7. Adăugați sau scoateți livrări din cursă

Puteți schimba conținutul și din formularul cursei, până la plecare.

- În pagina **Livrări** sau **Loturi**, apăsați **Adăugă o linie** și selectați documentele.
- Pentru a scoate un document, apăsați **X** pe rândul lui.
- Salvați cursa. Odoo actualizează opririle.

![Pagina Livrări a cursei, cu butonul X pe fiecare rând](images/base_09_livrari_cursa.png)

O livrare dintr-un lot se scoate doar împreună cu lotul, din pagina **Loturi**.

## 8. Uniți două curse

Unirea ajută când două curse mici încap într-un singur camion.

- În lista **Curse**, bifați cursele de unit.
- Apăsați **Unește**.

![Lista curselor, cu două curse bifate și butonul Unește încadrat](images/base_21_unire_curse.png)

Cursele trebuie să aibă aceeași dată și același depozit și să nu fi plecat. Rămâne cea mai veche cursă cu vehicul; dacă niciuna nu are vehicul, rămâne cea mai veche. Celelalte devin **Anulată**.

## 9. Închideți o cursă care nu mai pleacă

- Deschideți cursa și apăsați **Închide cursa**.
- Confirmați.

![Cursa în planificare, cu butonul Închide cursa încadrat](images/base_22_inchidere_cursa.png)

Livrările revin în lista celor nealocate și nu mai sunt alocate automat. În ziua respectivă, Odoo nu mai deschide altă cursă pentru aceeași zonă. Dacă aveți nevoie de una, creați-o manual.

## 10. Marcați cursa pregătită

- După ce ați stabilit și ordinea opririlor, apăsați **Marchează pregătită**.

Cursa trece în starea **Pregătită** și apare pe telefonul șoferului în ziua plecării. Odoo nu mai adaugă singur livrări în ea. Dumneavoastră le puteți muta în continuare.

Odoo trimite șoferului un e-mail cu data, vehiculul și opririle în ordine. Dacă ruta este calculată, e-mailul arată și orele de sosire.

Dacă schimbați apoi șoferul, data sau vehiculul, Odoo trimite un e-mail nou. Șoferul înlocuit află că nu mai are cursa.

:::{note}
La schimbarea opririlor sau a ordinii lor nu pleacă niciun e-mail. Apăsați **Trimite șoferului** când planul este gata.
:::

Pentru a reveni, apăsați **Înapoi în planificare**. Odoo anunță șoferul că nu mai are cursa. Îl anunță și când închideți o cursă pregătită.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „… este în lotul …. Mutați lotul, nu livrarea.” | Schimbați cursa pe lot sau trageți cardul în planificator. |
| „Lotul … are mai multe adrese, deci nu poate intra într-o cursă” | Faceți câte un lot pentru fiecare adresă. |
| „Lotul … are mai mulți clienți, deci nu poate intra într-o cursă” | Faceți câte un lot pentru fiecare client. |
| „… pleacă din …, dar … pleacă din ….” | Alegeți o cursă din același depozit. |
| „… are starea „Pe drum”, deci nu se mai pot adăuga livrări.” | Alegeți o cursă care nu a plecat. |
| „Aceste livrări sunt validate și puteau ieși din … doar până la …” | Cereți unui administrator de inventar să facă mutarea. |
| „Doar un planificator de curse poate muta livrările între curse.” | Cereți rolul **Planificator** sau rugați un planificator să facă mutarea. |
| „… nu are livrări.” | Adăugați cel puțin o livrare, apoi marcați cursa pregătită. |
| „Cursa nu are șofer, deci nu a fost anunțat nimeni.” | Alegeți vehiculul sau șoferul. |
| „… nu are o adresă de e-mail validă, deci șoferul nu a fost anunțat…” | Completați e-mailul pe contactul șoferului, apoi apăsați **Trimite șoferului**. Cursa poate pleca și așa. |
| „… nu a fost anunțat despre această cursă. Folosiți butonul Trimite șoferului.” | Apăsați **Trimite șoferului**. |
| „Selectați cel puțin două curse de unit.” | Bifați încă o cursă. |
| O comandă nouă vine după marcarea cursei | Livrarea rămâne la **Nealocate**. Trageți-o în cursă. |
| Schimbați **Data planificată** pe o livrare | Livrarea iese din cursă. Dacă este în lot, iese tot lotul. |
| Anulați o livrare | Livrarea iese din cursă. |
| Nu vedeți cursele închise sau terminate | Scoateți filtrul **Nefinalizate** din lista **Curse**. |

**Proces:** DS004
