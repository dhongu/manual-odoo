# Confirmarea soldurilor cu partenerii (Extras de cont)

Trimiteți clienților și furnizorilor un extras de cont cu soldul la o dată aleasă. Extrasul servește la inventarierea anuală a creanțelor și datoriilor. Pentru aceasta, alegeți de regulă data de 31 decembrie. Stabiliți cu contabilul ce parteneri intră în confirmare.

Lucrați în două moduri: tipăriți pentru câțiva parteneri sau creați o campanie pentru toți cei cu sold. Trimiterea și răspunsurile sunt în [Confirmări de sold: trimitere și răspunsuri](confirmarea-soldurilor-cu-partenerii-trimitere-si-raspunsuri.md).

Ecranele apar numai dacă funcția este instalată la firma dumneavoastră.

## Înainte de a începe

- Facturile și plățile până la data aleasă sunt confirmate și reconciliate.
- Aveți drepturi de contabil sau de administrator.
- Semnatarii sunt completați în **Setări → Utilizatori și companii → Companii**, pagina **Confirmare sold**.

## 1. Alegeți partenerii pentru tipărire

- Deschideți **Contabilitate → Clienți → Clienți**, în vederea listă.
- Bifați partenerii.
- Apăsați **Tipăriți** și alegeți **Confirmare sold**.

![Lista de clienți cu un partener bifat și meniul Tipăriți deschis](images/csp_01_tiparire_lista.png)

:::{tip}
Pentru un singur partener, deschideți fișa lui și alegeți **Confirmare sold** din meniul cu rotiță de lângă nume.
:::

## 2. Completați parametrii

- **La data**: data la care se calculează soldul.
- **Tip partener**: **Client**, **Furnizor** sau **Ambele**.
- **Monedă**: **Toate monedele**, **Doar moneda companiei** sau **O anumită monedă**. La ultima, completați și **Moneda documentelor**.

![Fereastra Confirmare sold cu data, tipul partenerului, moneda și butoanele de tipărire](images/csp_02_parametri.png)

- **Data emiterii** este data scrisă pe document.
- **Termen de răspuns (zile)** este 10 implicit. Îl puteți modifica.
- **Afișează avansurile** arată avansurile din 419 și 409 pe un rând separat. Ele nu intră în sold.
- **Afișează documentele deschise** listează documentele cu rest la data aleasă.
- **Plăți nealocate separat** pune plățile nealocate, avansurile și notele într-un tabel aparte. Aceste sume din 411 sau 401 intră în sold.
- **Titlul documentului** gol înseamnă „EXTRAS DE CONT”.
- Semnatarii pot fi modificați doar pentru acest document.

Apăsați **Tipărire** pentru PDF sau **Export XLSX** pentru Excel.

## 3. Verificați extrasul

- Verificați soldul: **Sold (creanță client)** sau **Sold (datorie furnizor)**.
- Comparați totalul tabelului cu soldul.

![Extrasul tipărit, cu soldul de 3.614 lei și totalul documentelor deschise](images/csp_03_extras_pdf.png)

Extrasul arată soldul la data aleasă, nu pe cel de azi. O factură plătită după acea dată apare cu restul de plată de la acea dată. La clienți, firma dumneavoastră apare ca **Unitatea creditoare**, iar la furnizori ca **Unitatea debitoare**. Pagina a doua este formularul de răspuns al partenerului.

La documente în valută, extrasul are tabele separate pe monede. Partenerul confirmă suma în valută. Contravaloarea în lei este informativă. Dacă reevaluarea este înregistrată pe partener, contravaloarea o include. Cu mai multe monede, partenerul completează moneda în formularul de răspuns.

## 4. Creați o campanie

- Deschideți **Contabilitate → Clienți → Confirmări de sold** și apăsați **Nou(ă)**.
- Completați **La data**.
- La **Tip cont**, alegeți **Creanțe**, **Datorii** sau **Ambele**. La **Ambele**, coloana **Sold** arată diferența dintre ele. Pentru inventariere, faceți câte o campanie pentru **Creanțe** și pentru **Datorii**.
- **Doar cu sold** omite partenerii cu sold zero la acea dată.
- Apăsați **Generează liniile**.

![Campania nouă, cu data, tipul de cont, opțiunea Doar cu sold și butonul Generează liniile](images/csp_04_campanie.png)

Lăsați **Parteneri** gol pentru toți partenerii cu sold. Celelalte opțiuni sunt în pagina **Document**.

## 5. Generați PDF-urile

Campania trece în **Generat**. Fiecare linie are partenerul, adresa, soldul și starea **Pregătit** sau **Fără email**.

- Apăsați **Generează PDF-urile** și așteptați, fără a apăsa din nou.
- Deschideți PDF-ul din coloana **PDF** și verificați câteva extrase.

E-mailul conține PDF-ul generat, fără semnătură. Dacă procedura firmei cere semnătură, semnați documentul și trimiteți-l pe altă cale.

![Campania generată, cu butoanele de generare și trimitere și cu cele trei linii](images/csp_05_linii.png)

:::{warning}
**Trimite email-urile** și **Generează și trimite** trimit imediat e-mailurile către parteneri. Trimiterea nu poate fi anulată.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ați ales **O anumită monedă** fără **Moneda documentelor**. | Completați moneda. Altfel documentul nu se tipărește. |
| Un partener lipsește din campanie. | Verificați **La data**, **Tip cont** și documentele neconfirmate. |
| La **Ambele**, un partener cu creanță egală cu datoria lipsește. | Diferența este zero. Faceți campanii separate pentru **Creanțe** și **Datorii**. |
| Partenerul are numai avansuri (409 sau 419). | Nu intră automat. Adăugați-l în **Parteneri** și debifați **Doar cu sold**. |
| Soldul diferă de cel așteptat. | Verificați data și plățile nereconciliate. |
| Partenerul nu are adresă de e-mail. | Completați adresa pe fișă sau trimiteți PDF-ul pe altă cale. |

**Proces:** CB030
