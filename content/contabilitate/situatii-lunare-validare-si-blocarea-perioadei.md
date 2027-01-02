# Situații lunare, validare și blocarea perioadei

Acest articol continuă [Închiderea de lună – checklist de închidere a perioadei](inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md).

## Înainte de a începe

- Toate verificările lunii sunt **Revizuit**.

## 1. Generați situațiile lunare

- În **Închidere Perioadă (RO)**, treceți cu mouse-ul peste cardul lunii și apăsați **⋮**.
- Alegeți **Situații lunare**.

![Meniul cardului, cu opțiunea Situații lunare](images/inl_06_meniu_card.png)

- Verificați perioada, apoi selectați formatul și rapoartele.
- Apăsați **Generează**.

![Fereastra Situații lunare, cu perioada, formatul și rapoartele](images/inl_07_situatii_lunare.png)

Odoo descarcă o arhivă și o atașează la checklist. Rapoartele depind de funcțiile instalate. O nouă generare înlocuiește arhiva.

Puteți alege rapoartele implicite în **Setări**, secțiunea **Situații lunare (RO)**.

## 2. Validați checklist-ul

:::{important}
Pentru decembrie, butonul **Validează** blochează exercițiul. **Resetare** redeschide checklist-ul, dar nu retrage data de blocare.
:::

Înainte de pas, postați toate notele din 31.12, în această ordine:

1. regularizările, inclusiv reevaluarea, amortizarea și salariile;
2. închiderea TVA;
3. rezerva legală (129 = 1061), dacă se constituie;
4. impozitul pe profit;
5. închiderea pe 121.

Validați decembrie numai când exercițiul este complet. O notă rămasă **Ciornă** nu mai intră în decembrie.

- Deschideți fișa lunii.
- Verificați că toate rezultatele sunt **Revizuit**.
- Apăsați **Validează**.

![Fișa lunii decembrie, cu verificările revizuite și butonul Validează](images/inl_08_buton_valideaza.png)

Checklist-ul devine **Finalizat**. Nu se trimite nimic la ANAF, chiar dacă etapa a doua se numește **Trimite**.

:::{warning}
Nu folosiți **Marchează ca finalizat** sau starea **Finalizat** de pe card. Ele nu creează procesul-verbal și nu blochează exercițiul.
:::

![Checklist finalizat, cu etapele verzi, procesul-verbal atașat și mesajul de blocare](images/inl_09_validata.png)

Odoo atașează procesul-verbal cu toate verificările. Tipăriți-l și semnați-l.

## 3. Verificați sau completați blocarea

- Deschideți **Contabilitate → Contabilitate → Închidere → Blochează datele…**.
- Dacă apare un avertisment despre ciorne, deschideți lista lor și rezolvați-le.
- Verificați **Blochează tot** și apăsați **Salvează**, dacă ați schimbat date.

![Fereastra de blocare, cu Blochează declarația fiscală, Blochează tot și butonul Salvează](images/inl_10_blocare_date.png)

| Câmp | Ce blochează |
|---|---|
| **Blochează vânzările** | Facturile de vânzare. |
| **Blochează achizițiile** | Facturile de furnizor. |
| **Blochează declarația fiscală** | Înregistrările cu TVA. Se completează din D300. |
| **Blochează tot** | Toate înregistrările. Se pot permite excepții. |
| **Blocare dură** | Toate înregistrările, pentru toți utilizatorii. |

:::{warning}
**Blocare dură** este ireversibilă. Nu o folosiți la închiderea lunară.
:::

:::{warning}
O notă nouă cu dată din perioada blocată este mutată la prima zi deschisă, fără avertisment. Verificați **Dată contabilă** după postare.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ianuarie–noiembrie. | Validarea nu blochează perioada. După depunerea declarațiilor, blocați luna din **Blochează datele…**. O perioadă închisă nu trebuie să mai permită modificări. |
| Un jurnal trebuie blocat separat. | Completați data de blocare pe jurnal. |
| Butonul de validare lipsește. | Au rămas verificări **Anomalie** sau **De revizuit**. |
| Trebuie corectată o lună închisă. | De regulă, corecția se înregistrează la data constatării, în luna deschisă. Pentru erori din anul precedent, folosiți de regulă contul 1174. Excepția de la blocare o decide contabilul-șef. |

**Proces:** CB013
