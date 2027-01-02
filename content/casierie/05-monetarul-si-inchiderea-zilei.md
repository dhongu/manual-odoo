# Monetarul și închiderea zilei

La sfârșitul zilei, casierul numără numerarul, înregistrează diferența față de registru și închide ziua. După închidere, Odoo blochează orice notă contabilă pe contul casei cu data zilei închise sau cu o dată anterioară.

## Cine lucrează în registru

| Rol | Ce poate face |
|---|---|
| Contabil, cu dreptul **Administrator** în aplicația **Contabilitate** | toate operațiunile, pe toate casele, inclusiv redeschiderea zilei |
| Casier, cu dreptul **Operator registru de casă** | numără numerarul, înregistrează diferența și închide ziua, doar pe casele la care este alocat |

Casierul deschide registrul din aplicația **Registru de casă**. Contabilul îl alocă în câmpul **Operatori casă** de pe jurnalul casei. Dacă lista este goală, niciun operator nu vede casa.

## Înainte de a începe

- Verificați că toate încasările, plățile și operațiile zilei sunt înregistrate în registrul de casă.
- Verificați cupiurile în meniul **Configurare → Cupiuri numerar**. Odoo are cupiurile pentru leu și euro; pentru altă valută, adăugați cupiurile.
- Dacă procedura internă cere numărarea zilnică, bifați pe jurnalul casei opțiunea **Monetar obligatoriu la închiderea zilei**.
- Cereți contabilului să verifice **Cont profit** și **Cont pierderi** de pe jurnalul casei, deoarece Odoo le propune pentru diferențe. Dacă jurnalul a rămas pe conturile generice 999, Odoo propune 65882 pentru lipsă și 7588 pentru plus.

![Lista cupiurilor de numerar, cu moneda, valoarea și tipul fiecărei cupiuri](images/zi_11_cupiuri.png)

## 1. Numărați numerarul

- Deschideți registrul zilei și apăsați **Numără numerarul**.

Odoo afișează pagina **Monetar**, cu un rând pentru fiecare cupiură activă din moneda casei.

- Completați coloana **Cantitate** cu numărul de bucăți din fiecare cupiură.

Odoo calculează **Numerar numărat** și **Diferență la numărare**, care este numerarul numărat minus **Sold final**. O lipsă apare cu roșu, iar un plus apare cu verde.

![Registrul zilei cu pagina Monetar completată, numerarul numărat și diferența la numărare](images/zi_12_monetar_numarare.png)

Dacă apăsați din nou **Numără numerarul**, Odoo adaugă doar cupiurile care lipsesc și păstrează cantitățile completate.

## 2. Tipăriți monetarul

- Apăsați **Tipărește monetarul**.

Odoo generează situația numerarului pe cupiuri, cu numerarul numărat, soldul scriptic și diferența.

- Semnați documentul împreună cu persoana care verifică și păstrați documentul lângă registrul zilei.

:::{tip}
Tipăriți monetarul înainte de a înregistra diferența. Astfel, documentul arată lipsa sau plusul constatat.
:::

![Monetarul tipărit, cu bancnotele și monedele pe grupuri, numerarul numărat, soldul scriptic și diferența](images/zi_13_monetar_pdf.png)

## 3. Înregistrați diferența

Butonul **Înregistrează diferența** apare doar dacă diferența nu este zero.

- Apăsați **Înregistrează diferența**.

Odoo deschide fereastra **Operațiune registrul de casă**, completată cu **Retragere** pentru o lipsă sau cu **Depunere** pentru un plus, și cu suma diferenței.

:::{important}
Odoo propune contul de pierderi sau de profit al jurnalului, dar nu alege contul potrivit situației. Verificați câmpul **Cont** împreună cu contabilul înainte de confirmare.
:::

| Situație | Cont |
|---|---|
| Lipsă care nu se impută nimănui | contul de pierderi al jurnalului: 6588, de preferat analiticul nedeductibil 65882 |
| Plus de casă | contul de profit al jurnalului, de regulă 7588 |
| Diferență în curs de clarificare | 473, temporar, până la clarificare |
| Lipsă imputată casierului, cu acordul lui, pe baza notei de constatare | 4282 |

Codul fiscal nu menționează expres lipsa de numerar. Varianta prudentă este să o tratați ca nedeductibilă la impozitul pe profit. Contabilul decide pe baza documentelor.

Dacă ați înregistrat deja lipsa pe cheltuială și o imputați ulterior, contabilul înregistrează 4282 = 7588.

- Verificați câmpul **Cont** și apăsați **Confirmare**.

![Fereastra Operațiune registrul de casă, completată cu diferența de la monetar](images/zi_14_inregistrare_diferenta.png)

Odoo adaugă mișcarea în registru și recalculează soldul. **Sold final** devine egal cu **Numerar numărat**, iar butonul **Înregistrează diferența** dispare.

![Registrul după înregistrarea diferenței, cu linia nouă și diferența la numărare zero](images/zi_15_monetar_inregistrat.png)

La o casă în valută, Odoo blochează butonul. Contabilul înregistrează diferența printr-o notă contabilă cu suma în valută.

## 4. Închideți ziua

:::{warning}
Închiderea unei zile blochează și toate zilele dinaintea ei, chiar dacă apar ca **Deschisă**. Închideți zilele în ordine, una câte una.
:::

- Apăsați **Închide ziua** și confirmați cu **Ok**.

![Fereastra de confirmare a închiderii zilei, cu efectul închiderii](images/zi_06_confirmare_inchidere.png)

Odoo trece registrul în starea **Închisă** și completează **Sold la închidere**, **Închisă de** și **Închisă la**.

Pe un registru închis, butoanele **Încasare**, **Plată**, **Operație** și **Închide ziua** dispar și apare butonul **Redeschide**. Registrul și monetarul nu se mai pot modifica sau șterge.

![Registrul închis, cu starea Închisă, soldul la închidere, utilizatorul și data închiderii](images/zi_07_registru_inchis.png)

Odoo blochează închiderea în următoarele cazuri:

- Data registrului este în viitor.
- Soldul final este negativ.
- Monetarul este obligatoriu, dar lipsește sau are o diferență neînregistrată.

## 5. Corectați o operațiune dintr-o zi închisă

Dacă încercați să postați o notă pe contul casei cu data unei zile închise, Odoo blochează nota. La fel blochează readucerea în ciornă și ștergerea unei astfel de note.

![Mesajul de blocare afișat la postarea unei note într-o zi închisă](images/zi_08_blocare_postare.png)

Corectați de regulă fără redeschidere:

- Înregistrați o notă de corecție sau un storno cu data la care ați constatat eroarea.
- Scrieți în notă numărul și data operațiunii corectate.

Dacă eroarea ține de un an precedent sau afectează TVA, cereți contabilului să facă nota.

Documentul justificativ păstrează data reală a operațiunii. Zilele închise rămân neschimbate, iar corecția apare în registrul zilei curente.

## 6. Redeschideți ziua

Butonul **Redeschide** apare doar contabilului. Redeschideți ziua doar dacă este necesar ca o corecție să apară chiar în ziua greșită. Nu redeschideți o zi dintr-o lună deja declarată fără acordul contabilului-șef.

:::{warning}
Odoo redeschide și zilele închise de după ziua selectată, pentru aceeași casă.
:::

- Deschideți registrul închis, apăsați **Redeschide** și confirmați cu **Ok**.

![Fereastra de confirmare a redeschiderii, cu avertismentul despre zilele următoare](images/zi_09_confirmare_redeschidere.png)

Odoo trece registrul în starea **Deschisă** și păstrează în istoric cine a închis, cine a redeschis și soldul de la închidere.

- Înregistrați corecția, apoi închideți din nou toate zilele redeschise, în ordine.

![Registrul redeschis, cu închiderea și redeschiderea vizibile în istoric](images/zi_10_registru_redeschis.png)

## Cazuri speciale

| Mesajul începe cu | Ce faceți |
|---|---|
| „Nu se poate închide o zi din viitor” | Închideți ziua după ce s-a încheiat |
| „Soldul registrului de casă … este negativ” | Înregistrați încasarea care lipsește sau corectați data unei note |
| „Numărați numerarul pe cupiuri înainte de închiderea registrului de casă” | Numărați numerarul, apoi închideți ziua |
| „Numerarul numărat în registrul de casă … diferă de soldul contului casei” | Verificați numărarea și înregistrați diferența |
| „Monetarul unei zile închise nu se poate modifica” | Redeschideți ziua, corectați și închideți din nou |
| „Doar un contabil poate redeschide un registru de casă închis” | Cereți contabilului să redeschidă ziua |
| „Nu sunteți alocat ca operator al casieriei” | Cereți contabilului să vă adauge în **Operatori casă** |
| „Nu sunt definite cupiuri pentru” | Adăugați cupiurile valutei în **Cupiuri numerar** |
