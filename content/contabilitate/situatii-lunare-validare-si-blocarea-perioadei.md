# Situații lunare, validare și blocarea perioadei

Acest articol continuă [Închiderea de lună – checklist de închidere a perioadei](inchiderea-de-luna-checklist-de-inchidere-a-perioadei.md).

## Înainte de a începe

- Toate verificările lunii sunt **Revizuit**.

## 1. Generați situațiile lunare

- În **Închidere Perioadă (RO)**, apăsați **⋮** pe cardul lunii.
- Alegeți **Situații lunare**.

![Meniul cardului, cu verificările rezolvate și opțiunea Situații lunare](images/inl_06_meniu_card.png)

- Selectați formatul și rapoartele.
- Apăsați **Generează**.

![Fereastra Situații lunare, cu perioada, formatul și rapoartele](images/inl_07_situatii_lunare.png)

Odoo creează o arhivă și o atașează la checklist. Rapoartele depind de funcțiile instalate. O nouă generare înlocuiește arhiva.

Puteți alege rapoartele implicite în **Setări**, secțiunea **Situații lunare (RO)**.

## 2. Validați și depuneți checklist-ul

:::{warning}
Pentru decembrie, butonul **Validează** blochează deja exercițiul, înainte de **Depune**. Data de blocare nu se retrage de aici.
:::

Înainte de pas, postați toate notele din 31.12, în această ordine:

1. regularizările de inventar și de sfârșit de an;
2. închiderea TVA;
3. impozitul pe profit;
4. închiderea pe 121.

Validați decembrie numai când contabilul confirmă că exercițiul este complet. O notă rămasă **Ciornă** nu mai intră în decembrie.

- Deschideți fișa lunii.
- Apăsați **Validează**. Butonul devine **Depune**.
- Apăsați **Depune**.

![Butonul Depune de pe fișa lunii, cu toate verificările rezolvate](images/inl_08_buton_depune.png)

Depunerea nu trimite nimic la ANAF. Ea marchează checklist-ul ca finalizat.

![Checklist finalizat, cu procesul-verbal atașat și mesajul de blocare](images/inl_09_validata.png)

Odoo atașează procesul-verbal cu toate verificările. Tipăriți-l și semnați-l.

## 3. Verificați sau completați blocarea

- Deschideți **Contabilitate → Contabilitate → Închidere → Blochează datele…**.
- Verificați avertismentul despre ciorne și deschideți **Revizuiește**.
- Verificați **Blochează tot** și apăsați **Salvează**, dacă ați schimbat date.

![Fereastra de blocare, cu avertismentul despre ciorne, Blochează tot și Blocare dură](images/inl_10_blocare_date.png)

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

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Ianuarie–noiembrie. | Validarea nu blochează perioada. După depunerea declarațiilor, blocați luna din **Blochează datele…**. O perioadă închisă nu trebuie să mai permită modificări. |
| Un jurnal trebuie blocat separat. | Completați data de blocare pe jurnal. |
| Butonul de validare lipsește. | Au rămas verificări **Anomalie** sau **De revizuit**. |
| Trebuie corectată o lună închisă. | De regulă, corecția se înregistrează la data constatării, în luna deschisă. Pentru erori din anul precedent, folosiți de regulă contul 1174. Excepția de la blocare o decide contabilul-șef. |

**Proces:** CB013
