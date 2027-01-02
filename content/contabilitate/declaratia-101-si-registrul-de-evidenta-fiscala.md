# Declarația 101 și registrul de evidență fiscală

Acest articol completează [Impozitul pe profit: calcul, D101 și registrul de evidență fiscală](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md).

Pentru anul fiscal 2026, D101 se depune și impozitul se plătește până la 25 iunie 2027. Alte termene se aplică la anul fiscal modificat și la dizolvare.

## Înainte de a începe

- Aveți un calcul postat, cu perioada **Anual** pentru D101. Excepție: la impozitul minim pe cifra de afaceri, calculul rămâne în **Ciornă**.
- Firma are CUI, adresă, județ și cod CAEN completate.
- În **Contabilitate → Configurare → Setări**, verificați persoana de contact și **Tip export**.

## 1. Exportați D101

:::{important}
Odoo generează fișierul, dar nu îl depune la ANAF.
:::

- Pe calculul anual postat, apăsați **Export D101 XML** sau **Export D101 XDP**.

Butoanele se văd în captura din articolul anterior, după postare.

Odoo atașează fișierul la calcul. Formatul dat de **Export D101 XDP** depinde de **Tip export**: XDP sau PDF.

- Pentru XML, validați și semnați cu ultima versiune a programului ANAF DUKIntegrator, apoi depuneți pe portalul ANAF.
- Pentru XDP sau PDF, deschideți fișierul în Adobe Reader, verificați, validați, semnați și depuneți pe portalul ANAF.

Verificați în formular rezultatul brut, profitul impozabil și impozitul de plată. Completați manual rândurile de detaliu pe care exportul nu le completează.

## 2. Generați registrul

Faceți registrul pentru fiecare perioadă pe care o declarați: trimestrial și anual, după caz.

- Deschideți **Contabilitate → Contabilitate → Registru de evidență fiscală** și apăsați **Nou(ă)**.
- Completați **An fiscal**, **Perioadă de declarare** și **Calcul impozit pe profit**.
- Apăsați **Generează din calcul**.

![Registrul nou, cu anul, perioada, calculul și butonul Generează din calcul](images/imp_09_registru_nou.png)

## 3. Verificați și închideți registrul

- Comparați **Bază impozabilă (registru)** cu baza din calcul.
- Verificați bifa **Reconciliat cu calculul**.
- Apăsați **Tipărește registrul**.
- După verificare, apăsați **Închide perioada**.

![Registrul generat, cu baza impozabilă, bifa de reconciliere și butoanele Tipărește registrul și Închide perioada](images/imp_10_registru_generat.png)

:::{important}
Un registru închis nu se mai modifică și nu se șterge. Pentru o corecție, apăsați **Redeschide**, corectați și închideți din nou.
:::

În exemplu, registrul are amenda de 500 lei, impozitul de 2.257 lei și pierderea dedusă de 2.000 lei. Baza este 14.109 lei, ca în calcul.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul de export nu apare. | Verificați că perioada este **Anual** și calculul este postat. Dacă datorați impozitul minim, nu postați calculul. |
| Mesaj despre CUI, CAEN sau județ. | Completați datele firmei. |
| Exportul este refuzat la un an cu pierdere mare. | Completați declarația manual, în formularul ANAF. |
| Apare rândul „Diferență față de calculul de impozit”. | Recalculați și regenerați registrul. |
| Lipsește formularul PDF ANAF. | Alegeți exportul XDP și anunțați administratorul. |
| Sponsorizare peste limită sau limită nefolosită. | Suma peste limită nu se mai reportează la sponsorizările din 2024 încoace. Limita nefolosită se poate redirecționa până la termenul D101. Verificați și sumele din anii anteriori. |
| Ați făcut sponsorizări. | Depuneți și D107, până la același termen. |
| Firma datorează impozitul minim pe cifra de afaceri. | Lăsați calculul în **Ciornă**. Odoo nu generează D101 în acest caz. Completați manual declarația. Vedeți [Impozitul minim pe cifra de afaceri](impozitul-pe-profit-calcul-d101-si-registrul-de-evidenta-fiscala.md#impozitul-minim-pe-cifra-de-afaceri). |

**Proces:** CB042
