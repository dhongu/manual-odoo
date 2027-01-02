# Retur de produse stocabile

Un retur la furnizor are loc când trimiteți înapoi marfă neconformă sau comandată în plus. Scoateți marfa din stoc și apoi înregistrați nota de credit primită de la furnizor.

Fluxul folosește aplicațiile **Achiziții**, **Inventar** și **Contabilitate**.

## Înainte de a începe

- Recepția comenzii este în starea **Efectuat**.
- Pașii comenzii și ai facturii sunt în articolul [Achiziție integrală produse stocabile](achizitie-integrala-produse-stocabile.md).

În exemplu, ați recepționat 10 scaune și 5 mese și returnați 3 scaune.

## 1. Deschideți recepția

- Deschideți comanda de achiziție.
- Apăsați butonul inteligent **Recepție** și deschideți recepția.

![Recepția validată, cu butonul Retur](images/ac002_01_receptie_efectuata.png)

## 2. Porniți returul

- Apăsați **Retur**.

Se deschide fereastra **Retur**, cu produsele recepției.

## 3. Completați cantitățile returnate

- Ștergeți întâi liniile produselor pe care nu le returnați.
- În coloana **Cantitate**, introduceți cantitatea returnată, de exemplu 3.
- Apăsați **Retur**.

Pentru a returna toată marfa, apăsați **Retur toate**. Dacă furnizorul trimite alte bucăți în loc, apăsați **Retur pentru schimb**.

:::{important}
Ștergerea unei linii poate readuce cantitatea inițială pe celelalte linii. Verificați cantitățile înainte de a apăsa **Retur**.
:::

![Fereastra Retur, cu cantitatea 3 și butonul Retur](images/ac002_02_cantitate_returnata.png)

## 4. Validați returul

Odoo creează o livrare către furnizor. **Document sursă** arată recepția de la care a pornit.

- Verificați produsele și cantitățile.
- Apăsați **Validează**.

![Returul în starea Pregătit, cu cantitatea și butonul Validează](images/ac002_03_retur_pregatit.png)

Dacă ați primit marfa pe aviz, nu bifați nimic în plus pe retur. La validare, Odoo stornează nota pe **408** a recepției.

Returul trece în starea **Efectuat**. Odoo scade marfa din stoc și din coloana **Primit** a comenzii.

De regulă, marfa primită pe aviz iese la prețul recepției. În unele cazuri, Odoo folosește costul curent: la cost standard, la evaluare pe lot sau dacă marfa recepției a fost deja consumată.

:::{important}
La recepția fără notă pe **408**, returul nu generează notă contabilă. Până la nota de credit, contul de stoc include și marfa returnată. Dacă nota nu sosește până la sfârșitul lunii, anunțați contabilul.
:::

![Returul validat, în starea Efectuat](images/ac002_04_retur_validat.png)

## 5. Creați nota de credit

Creați nota de credit după ce primiți factura de stornare de la furnizor. Dacă a sosit deja prin e-Factura, lucrați pe documentul primit și nu creați altul.

Dacă furnizorul nu emite documentul, anunțați contabilul înainte de 15 ale lunii următoare returului. Dacă returul și documentul sunt în luni diferite, întrebați-l în ce lună se corectează TVA-ul.

- Deschideți **Achiziții → Comenzi → Comenzi de achiziție**.
- Selectați comanda și apăsați **Creați facturi**.

Odoo creează o **Notă credit furnizor** în starea **Ciornă**, pentru cantitatea returnată. Ștergeți liniile cu cantitatea 0.

- Completați **Data facturii** și **Referință factură** cu data și numărul documentului furnizorului.
- Lăsați nebifat **Reducere de preț**. Bifa este pentru o reducere de preț fără retur de marfă.

![Nota de credit în starea Ciornă, pentru 3 scaune](images/ac002_05_nota_credit_ciorna.png)

**Alte variante.** Puteți încărca fișierul notei cu **Încarcă factură**, de pe comandă. Puteți porni și din factura inițială, cu butonul **Notă credit**. Folosiți o singură variantă pentru același retur.

## 6. Confirmați nota de credit

- Comparați cantitățile, prețurile și totalul cu documentul furnizorului.
- Apăsați **Confirmă**.

Nota trece în starea **Postat**.

![Nota de credit în starea Postat](images/ac002_06_nota_credit_postata.png)

## 7. Verificați nota contabilă

- Deschideți pagina **Elemente jurnal**.

Odoo înregistrează sumele cu minus, pe stoc, **TVA deductibilă** și **Furnizori**. La marfa primită pe aviz, nota de credit folosește contul **408** în locul contului de stoc. Verificați nota cu contabilul.

![Elementele de jurnal ale notei de credit, cu sume negative](images/ac002_07_note_contabile.png)

## 8. Legați nota de factură

- Deschideți factura inițială.
- Sub total, la **Debit nealocat**, apăsați **Adaugă** lângă nota de credit.

Soldul de plată al facturii scade cu valoarea notei.

![Secțiunea Debit nealocat sub totalul facturii furnizor](images/ac002_08_debit_nealocat.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Returnați marfa înainte de factură. | Nu creați notă de credit. Factura se creează pentru cantitatea rămasă. Dacă furnizorul facturează tot, înregistrați factura și apoi stornarea lui. |
| Furnizorul trimite alte bucăți în locul celor returnate. | La pasul 3, apăsați **Retur pentru schimb**. Odoo creează și o recepție nouă. |
| Butonul **Retur** nu apare. | Verificați dacă recepția este anulată sau în ciornă. |
| Factura inițială este deja plătită. | Nota rămâne ca sumă de recuperat. Cereți banii sau folosiți suma la o factură următoare. |
| Nota de credit este în altă monedă. | Anunțați contabilul înainte de confirmare. TVA-ul se corectează la cursul facturii inițiale. |
| Contul **408** are sold pentru recepția returnată. | După factură și înainte de nota de credit, soldul este normal. Dacă rămâne sold și după nota de credit, anunțați contabilul. |

**Proces:** AC002
