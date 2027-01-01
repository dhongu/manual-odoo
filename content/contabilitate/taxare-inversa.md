# Taxarea inversă la vânzarea din magazin

Pentru unele bunuri, vânzarea între două firme plătitoare de TVA se facturează fără TVA (art. 331 din Codul fiscal). TVA-ul îl înregistrează cumpărătorul. Odoo alege taxa după statutul clientului.

## Înainte de a începe

- Contabilul a stabilit produsele cu taxare inversă și a verificat lista din lege la data vânzării.
- Firma dumneavoastră este plătitoare de TVA.
- Casa de marcat are o poziție de 0% rezervată taxării inverse.

| Client | Taxa de pe linie | Document |
|---|---|---|
| Firmă plătitoare de TVA | 0%, cu taxare inversă | Factură obligatorie |
| Firmă neplătitoare de TVA | Cota obișnuită | Bon, factură la cerere |
| Persoană fizică | Cota obișnuită | Bon, factură la cerere |

## 1. Porniți regimul pe poziția fiscală

- Deschideți **Contabilitate → Configurare → Poziții fiscale** și poziția clienților plătitori de TVA.
- Bifați **Taxare inversă art. 331** ①.

![Poziția fiscală a plătitorilor de TVA cu taxarea inversă bifată](images/ti_01_pozitie.png)

**Atenție:** nu bifați opțiunea pe poziția neplătitorilor. Regimul s-ar aplica invers.

## 2. Marcați taxa produselor

Produsele cu taxare inversă au o taxă a lor, separată de cota obișnuită.

- Deschideți **Contabilitate → Configurare → Taxe** și taxa acestor produse.
- Verificați cota ① și bifați **Taxare inversă art. 331** ②.

![Taxa 21% Cherestea cu taxarea inversă bifată](images/ti_02_taxa.png)

- Puneți taxa pe fișa fiecărui produs, la **Taxe pe vânzări**.

**Atenție:** la telefoane, tablete, laptopuri, console și circuite integrate, taxarea inversă se aplică numai de la 22.500 lei pe factură, fără TVA. Odoo nu verifică pragul.

**Atenție:** nu bifați opțiunea pe cota obișnuită. Toate produsele vândute firmelor ar ieși fără TVA.

## 3. Verificați taxa de 0%

- Deschideți taxa **0% R331**.
- Completați **Cod ECR** ① cu poziția rezervată pe casa de marcat.
- Verificați că **Înlocuiește** ② conține taxa produselor, iar poziția fiscală ③ este cea a plătitorilor.

![Taxa 0% R331 cu poziția fiscală, codul pentru casa de marcat și taxa înlocuită](images/ti_02b_taxa_331.png)

## 4. Pregătiți casa

- Deschideți **Punct de vânzare → Configurare → Setări**, secțiunea **Contabilitate**.
- Bifați **Taxe flexibile** ①.
- La **Permis** ②, adăugați poziția plătitorilor de TVA. Lăsați gol câmpul **Implicit**.

![Setările casei cu Taxe flexibile și poziția plătitorilor permisă](images/ti_03_casa.png)

- Salvați, apoi închideți și redeschideți casa.

## 5. Vindeți la casă

- Verificați pe fișa clientului că firma este plătitoare de TVA la data vânzării.
- La casă, alegeți clientul ①.
- Adăugați produsul și verificați prețul fără TVA ②.
- Apăsați **Plată** ③, alegeți metoda de plată și **Validează**.

![Vânzarea de cherestea către o firmă plătitoare, cu totalul fără TVA](images/ti_04_vanzare.png)

În exemplu, prețul de raft este 70,00 lei cu TVA. Firma plătește 57,85 lei, adică prețul fără TVA.

Opțiunea **Factură** este deja bifată și nu se poate debifa. Odoo arată mesajul „Comanda conține bunuri cu taxare inversă (art. 331)”.

## 6. Verificați factura și bonul

- Deschideți factura și verificați cota 0% și mențiunea legală.

![Factura cu taxa de 0% și mențiunea privind taxarea inversă](images/ti_05_factura.png)

- Pe bonul fiscal, verificați că produsele au ieșit pe cota rezervată taxării inverse.
- Trimiteți factura în [e-Factura](e-factura-clienti.md).
- La sfârșitul lunii, verificați rândul 13 din [decontul de TVA](decontul-de-tva-d300-generare-verificare-si-depunere.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Totalul rămâne cu TVA la o firmă plătitoare | Verificați statutul de TVA și poziția fiscală de pe fișa clientului, apoi reîncărcați datele la casă. |
| Factura este fără TVA, dar totalul rămâne 70,00 lei | Prețul nu s-a recalculat. Opriți vânzarea și anunțați consultantul. |
| Odoo refuză postarea facturii | Clientul nu este plătitor de TVA. Corectați statutul sau folosiți taxa obișnuită. |
| Comanda a fost făcută fără client | Anunțați contabilul. Vânzarea trebuie facturată și corectată. |
| Clientul returnează marfa | Faceți returul din comanda inițială. Factura de retur păstrează taxarea inversă. |
| Cumpărați bunuri cu taxare inversă | Contabilul marchează și taxa de achiziție. Odoo înregistrează TVA-ul colectat și deductibil pe aceeași factură. |

## Articole conexe

- [Vânzarea cu factură la casă](../punct-de-vanzare/factura-la-casa.md)
- [Garanția SGR: vânzare, returnare și decontare](sgr.md)

**Proces:** VM004
