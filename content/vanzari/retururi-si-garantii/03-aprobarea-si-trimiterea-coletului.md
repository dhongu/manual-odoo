# Aprobarea cererii și trimiterea coletului

Echipa decide fiecare cerere. După aprobare, clientul primește fișa de retur și trimite coletul.

## 1. Deschideți cererile de aprobat

- Deschideți **Retururi → Retururi → De aprobat**. Aici sunt cererile în ciornă și cele trimise de clienți.

![Lista Cereri de aprobat, cu o cerere în starea Trimis](../images/rma_10a_de_aprobat.png)

Cererile aprobate apar în **Retururi → Retururi → Retururi și garanții**, cu filtrul **În lucru**. **Toate cererile** le arată și pe cele închise.

![Registrul Retururi și garanții, cu cererile în lucru și starea fiecăreia](../images/rma_10_registru_lista.png)

## 2. Creați o cerere în numele clientului

- Pe comanda de vânzare confirmată, apăsați **Retur / garanție**. Odoo pregătește cererea cu produsele comenzii.

![Comanda de vânzare, cu butonul Retur / garanție](../images/rma_23_comanda_buton_retur.png)

- Alegeți **Tip** și motivul de pe fiecare linie, apoi salvați.
- Apăsați **Trimite** sau direct **Aprobă și trimite fișa**.

Puteți crea cererea și din registru, cu **Nou(ă)**. Cererea primește ca **Responsabil** agentul comenzii.

## 3. Analizați cererea

- Verificați **Tip**, **Responsabil** și **Termen limită**.
- Comparați **Total**, **Taxă de manipulare** și **De returnat clientului**. Sumele sunt cu TVA.
- Pe fiecare linie, verificați **Motiv**, **Taxă %** și **Ce s-a întâmplat**.

![Cererea trimisă, cu butoanele Aprobă și trimite fișa și Refuză](../images/rma_12_cerere_decizie.png)

Dacă motivul cere poze și clientul nu a trimis niciuna, Odoo afișează un avertisment. Cereți pozele înainte de aprobare.

**Termen limită** este data până la care ați promis un răspuns. Câmpul nu se completează singur din setarea **Răspundem în**; îl scrieți manual. La aprobare, Odoo programează o activitate cu această dată.

## 4. Aprobați sau refuzați cererea

- Pentru aprobare, apăsați **Aprobă și trimite fișa**. Cererea trece în **Aprobat**, iar clientul primește pe e-mail fișa de retur.

![E-mailul de aprobare, cu fișa de retur atașată](../images/rma_24_email_aprobare.png)

- Pentru refuz, scrieți explicația în pagina **Ce îi spunem clientului**. Apoi apăsați **Refuză** și confirmați.

La refuz, cererea trece în **Refuzat**, iar clientul primește un e-mail cu explicația.

## 5. Clientul trimite coletul

- Clientul descarcă fișa cu **Descarcă fișa de retur (PDF)** și o pune în colet.
- Trimite coletul la adresa de pe fișă.
- Opțional, completează **Numărul AWB cu care ai trimis coletul** și apasă **Am trimis coletul**.

![Fișa de retur cu codul de bare, adresele și produsele](../images/rma_09_fisa_retur_pdf.png)

![Pagina cererii aprobate în portal, cu descărcarea fișei și câmpul AWB](../images/rma_07_portal_stadiu.png)

Când clientul scrie numărul AWB, cererea trece în **Așteptăm coletul**. Echipa poate face același lucru cu butonul **Coletul e pe drum**.

Următorul articol: [Recepția coletului și verificarea produselor](04-receptia-si-verificarea.md).

**Proces:** VZ025
