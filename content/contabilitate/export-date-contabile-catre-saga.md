# Export date contabile către SAGA

Acest articol descrie exportul lunii din Odoo și importul manual al fișierelor în SAGA. Meniul apare numai dacă funcția de export SAGA este instalată.

Codurile SAGA și opțiunile de configurare le stabiliți cu consultantul, înainte de primul export. Pașii sunt în articolul [Interfața SAGA: coduri și import de date](interfata-saga-coduri-si-import-de-date.md).

## Înainte de a începe

- Aveți drepturi de administrator de facturare.
- Facturile lunii sunt **postate**.
- Facturile furnizorilor au completată **Referință factură**.
- Extrasele de bancă și casa sunt **reconciliate** cu facturile.
- Furnizorii au țara completată.
- Partenerii au coduri SAGA, sau Odoo le generează la export.

## 1. Deschideți exportul

- Deschideți **Contabilitate → Contabilitate → SAGA → Export SAGA**.

![Meniul Export SAGA](images/sag_01_meniu.png)

## 2. Completați fereastra

- La **Tip dată**, lăsați **Data documentului**.
- La **Data**, selectați prima și ultima zi a lunii.
- Bifați **Format DBF** și **Format XML**.
- La **Tip export**, selectați **Global-Valoric**.
- La **Jurnale**, nu selectați nimic, ca să exportați toate jurnalele.
- Lăsați **Opțiuni** ca luna trecută.
- Apăsați **Export** și așteptați finalizarea.

:::{important}
Cu **Ignoră erorile** bifat, exportul continuă peste documentele cu erori. Citiți mesajele după export.
:::

Dacă exportul se oprește la un pas, apăsați **Generează bucățile rămase**.

![Fereastra Export SAGA completată pentru noiembrie 2026](images/sag_02_fereastra_export.png)

## 3. Verificați mesajele

- Citiți mesajele. Roșu înseamnă eroare, portocaliu avertisment, albastru informare.
- Corectați în Odoo documentele cu erori, de exemplu un partener fără cod SAGA. Apoi refaceți exportul.
- Apăsați numele arhivei **ExportOdoo_….zip** pentru a o descărca, apoi dezarhivați-o.

![Exportul finalizat, cu arhiva și mesajele](images/sag_03_rezultat.png)

## 4. Verificați controlul total

- Derulați la **Reconciliere (venituri vs. total exportat)**.
- **Diferență** trebuie să fie zero sau să o puteți explica. Controlul acoperă numai veniturile.

:::{warning}
Nu apăsați **Trimite în SAGA** pentru importul manual. Butonul trimite fișierele direct către SAGA.
:::

![Controlul total, cu diferența zero și butonul Trimite în SAGA](images/sag_04_control_total.png)

## 5. Importați fișierele în SAGA

Importați în această ordine:

| Ordine | Ce importați | Fișiere | Format |
|---|---|---|---|
| 1 | Furnizori și clienți | FUR_…, CLI_… | XML |
| 2 | Facturi de achiziție | XML cu IN sau INV în nume | XML |
| 3 | Facturi de vânzare | XML cu IE sau IEV în nume | XML |
| 4 | Note contabile, fără bancă și casă | NC_… | DBF |
| 5 | Încasări și plăți | I_…, P_… | XML |

:::{warning}
Nu importați aceleași facturi sau aceiași parteneri și din XML, și din DBF. Nu importați fișierele NC_ ale jurnalelor de bancă și casă: operațiunile lor sunt în I_ și P_.
:::

Nu refaceți în SAGA reevaluarea valutară, amortizarea sau repartizarea 471/472, dacă notele vin din Odoo.

După import, comparați balanța din SAGA cu cea din Odoo, inclusiv TVA, 401, 4111 și 512.

Numele fișierelor din arhivă pot diferi puțin, în funcție de jurnale. Numai fișierele cu documente apar în arhivă.

## 6. Refaceți sau descărcați din nou un export

- Deschideți **Contabilitate → Contabilitate → SAGA → Exporturi SAGA**.
- Deschideți exportul.

![Lista exporturilor salvate](images/sag_05_exporturi.png)

- Apăsați **Descarcă** pentru arhiva veche, sau **Exportă din nou** pentru același interval și aceleași opțiuni.

![Exportul salvat, cu butoanele Descarcă și Exportă din nou](images/sag_06_export_salvat.png)

:::{warning}
Dacă luna este deja în SAGA, importați din noua arhivă numai documentele care lipsesc.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Vreți doar documentele create sau modificate. | La **Tip dată** selectați data modificării. |
| Aveți nevoie de cantități în SAGA. | Alegeți exportul cantitativ-valoric și verificați configurarea gestiunilor. |
| Conexiunea cade în timpul exportului. | Căutați întâi în **Exporturi SAGA**: arhiva poate fi deja salvată. |
| Diferența de control nu este zero. | Verificați dacă ați exclus jurnale, dacă ați inclus documente anulate sau dacă o factură de furnizor este pe un cont de venituri. |
| Firma aplică TVA la încasare. | TVA exigibilă o calculează SAGA la import. Comparați cu decontul din Odoo. |

**Proces:** CB006
