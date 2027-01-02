# Taxele implicite pentru servicii

Planul de conturi românesc are taxe separate pentru bunuri și pentru servicii, chiar la aceeași cotă: **21% G** pentru bunuri și **21% S** pentru servicii. Într-o factură internă nu observați nicio diferență, pentru că TVA, contul și rândul din decont sunt aceleași.

Diferența apare la partenerii din Uniunea Europeană. Poziția fiscală înlocuiește taxa produsului cu cea intracomunitară, iar tipul taxei hotărăște rândul din D300 și codul din D390. Un serviciu cu taxa de bunuri se declară ca livrare sau achiziție de bunuri.

Odoo propune pe orice produs nou o singură pereche de taxe, cea de bunuri. Cu setarea de mai jos, produsele de tip serviciu primesc taxele lor. Ecranele apar numai dacă funcțiile sunt instalate în baza dumneavoastră.

| Operațiune cu o firmă din UE | Cu taxa de servicii | Cu taxa de bunuri |
|---|---|---|
| Vânzare | **0% EU S**: D300 rd. 3 și 3.1, D390 cod P | **0% EU G**: D300 rd. 1, D390 cod L |
| Achiziție, cu taxare inversă | **21% EU S**: D300 rd. 7, 7.1, 22 și 22.1, D390 cod S | **21% EU G**: D300 rd. 5, 5.1, 20 și 20.1, D390 cod A |

## Înainte de a începe

- Firma folosește planul de conturi românesc, iar țara fiscală este România.
- Aveți drepturi de administrator în Contabilitate pentru setare.

## 1. Verificați setarea

- Deschideți **Contabilitate → Configurare → Setări**, secțiunea **Taxe**.
- Verificați **Taxe implicite** ①: **21% G** la vânzare și la cumpărare.
- Verificați **Taxe implicite pentru servicii** ②: **21% S** în **Taxă de vânzare** și în **Taxă de cumpărare**.
- Dacă ați schimbat ceva, apăsați **Salvează**.

![Taxele implicite pentru bunuri și pentru servicii](images/tsv_01_setari.png)

La o firmă neplătitoare de TVA, câmpul **Taxă de vânzare** nu apare, iar serviciile nu primesc taxă la vânzare.

## 2. Creați un serviciu

- Deschideți **Contabilitate → Clienți → Produse** și apăsați **Nou(ă)**.
- Completați numele și alegeți **Tip produs**: **Service** ①.
- Verificați că **Taxe pe vânzări** ② și **Taxe de achiziție** ③ au trecut din **21% G** în **21% S**.
- Salvați.

![Un serviciu nou, cu taxele 21% S](images/tsv_02_serviciu.png)

Alegeți întâi tipul și abia apoi o taxă diferită, de exemplu cota de 11%. La trecerea pe **Service**, Odoo înlocuiește orice taxă aflată pe produs, chiar dacă ați ales-o dumneavoastră.

La trecerea înapoi pe **Bunuri**, **21% S** redevine **21% G**. O taxă aleasă de mână, de exemplu **11% S**, rămâne pe produs, deci o corectați dumneavoastră.

## 3. Corectați produsele existente

Setarea lucrează numai când alegeți tipul pe formular. Produsele create înainte sau importate din fișier își păstrează taxele, așa că merită verificate o dată.

- Deschideți **Contabilitate → Furnizori → Produse** și vizualizarea listă.
- Aplicați filtrul **Servicii** ①.
- Căutați **21% G** în coloana **Taxe de achiziție** ②, deschideți produsul și puneți **21% S**.
- Repetați din **Contabilitate → Clienți → Produse**, unde lista arată **Taxe pe vânzări**.

![Servicii existente cu taxa de achiziție pentru bunuri](images/tsv_03_lista.png)

Schimbarea produsului nu modifică facturile deja create. Dacă o factură din UE are taxa greșită, corectați-o înainte de a depune [D300](decontul-de-tva-d300-generare-verificare-si-depunere.md) și [D390](d390-declaratie-recapitulativa-ue.md). Dacă declarațiile sunt depuse, verificați dacă trebuie rectificate.

## 4. Verificați taxa pe factură

Poziția fiscală pornește de la taxa produsului. Nu alegeți manual taxa intracomunitară pe produs, pentru că ar apărea și pe facturile interne.

- Creați o factură către o firmă din UE cu cod de TVA.
- În fila **Alte informații**, verificați **Poziție fiscală**: **Schema intracomunitară (TVA)**.
- Pe linia serviciului, verificați taxa **0% EU S**. La o factură de la un furnizor din UE, taxa este **21% EU S**.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Serviciu obișnuit pentru o persoană fizică din UE. | TVA este din România, cu **21% S**. Verificați că factura nu are 0%. Vedeți [Pragul OSS](oss.md), pasul 1. |
| Serviciu electronic pentru o persoană fizică din UE, sub pragul OSS. | Alegeți **21% VD** pe linia facturii, nu pe produs. Vânzarea se declară la rd. 17 din D300. Vedeți [Pragul OSS](oss.md), pasul 1. |
| Serviciu electronic pentru o persoană fizică din UE, peste pragul OSS. | Se aplică TVA din statul clientului. Taxa OSS trebuie să conțină **21% S** în **Înlocuiește**. Vedeți [Pragul OSS](oss.md), pasul 5. |
| Serviciu legat de un imobil, transport de călători sau eveniment în alt stat UE, pentru o persoană fizică. | TVA este din acel stat de la prima vânzare, fără prag, și se poate declara prin OSS. Alegeți taxa pe factură. Vedeți [Pragul OSS](oss.md), „Cazuri speciale”. |
| Blocul **Taxe implicite pentru servicii** lipsește din setări. | Verificați **Țară Fiscală** în aceeași pagină. |
| Serviciul nou primește **21% G**. | Completați cele două câmpuri din setare, apoi alegeți din nou **Service** pe produs. |

## Articole conexe

- [Taxare inversă](taxare-inversa.md)
- [D390 — Declarație recapitulativă UE](d390-declaratie-recapitulativa-ue.md)
- [Decontul de TVA (D300)](decontul-de-tva-d300-generare-verificare-si-depunere.md)
