# DVI: onorariul comisionarului vamal și urmărirea declarațiilor

Acest articol continuă [Declarația vamală de import (DVI) în Odoo](declaratia-vamala-de-import-dvi-in-odoo.md). Faceți întâi DVI-ul pentru factura mărfii.

## 7. Înregistrați onorariul comisionarului vamal

Onorariul nu se introduce în fereastra DVI. Comisionarul este un furnizor obișnuit, cu factura lui.

- Creați un produs de tip serviciu, **Onorariu comisionar vamal**.
- În pagina **Achiziții**, bifați **Este un cost adițional**.
- La **Cont de cheltuieli**, alegeți 473000. Onorariul legat direct de marfă intră în cost. Folosiți 622 numai cu acordul contabilului.
- La **Taxe de achiziție**, puneți cota de pe factura comisionarului.

Taxa depinde de baza din DVI:

- onorariul nu este în baza B00: factura are TVA 21%;
- onorariul este în baza B00: factura este fără TVA, cu scutirea de la art. 294 alin. (1) lit. d).

Verificați în declarație dacă onorariul este în bază. Dacă lipsește, întrebați comisionarul de ce.

Apoi:

- Înregistrați factura în **Contabilitate → Furnizori → Facturi** și confirmați.
- Apăsați **Creați costuri adiționale**.
- La **Transferuri**, alegeți recepția mărfii, apăsați **Calculează**, apoi **Validează**.

Dacă butonul lipsește, verificați coloana **Costuri adiționale** de pe linia facturii.

![Factura comisionarului cu butonul Creați costuri adiționale și contul 473](images/dvi_07_broker.png)

Nota este 371 = 473. În exemplu, 350 lei închid contul 473, iar costul unitar ajunge la 108,50 lei.

Pe factura comisionarului apare și butonul **DVI**. Nu îl folosiți aici.

:::{important}
Dacă comisionarul a plătit taxa vamală și TVA în numele firmei, suma stinge 446200. Nu o înregistrați încă o dată la cost sau la TVA.
:::

## 8. Urmăriți declarațiile

Deschideți **Contabilitate → Contabilitate → DVI — Costuri vamale**. Lista este grupată pe lună și are căutare după **Număr DVI**.

**Total** cuprinde numai taxa vamală, nu și TVA-ul. Costurile pentru comisionar și transport nu apar aici. Le găsiți în costurile adiționale din **Inventar**.

![Lista declarațiilor, grupată pe lună, cu numărul DVI](images/dvi_08_lista.png)

**Proces:** CB027
