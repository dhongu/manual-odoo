# Instrumente de plată: cecuri și bilete la ordin emise, scadențar și corectare

Continuare la [Instrumente de plată: cecuri, bilete la ordin și cambii](instrumente-de-plata-cecuri-bilete-la-ordin-si-cambii.md).

## 8. Emiteți un BO sau o cambie

- În **Instrumente de Plată**, apăsați **Nou(ă)**.
- La **Tip instrument**, selectați **Bilet la ordin de plătit (403)** sau **Cambie de plătit (403)**.
- Completați furnizorul, valoarea, datele și factura acoperită.
- La **Data operației**, completați data predării. Apăsați **Înregistrează**.

![BO emis către furnizor, cu factura acoperită](images/ipl_10_bo_emis.png)

Nota este 401 = 403, iar factura furnizorului apare **Plătit**.

Un cec emis (**Cec emis**) se completează la fel. El nu face notă la înregistrare, iar factura rămâne de plată.

## 9. Marcați plata la scadență

Faceți pasul după ce plata apare în extras.

- Completați **Data operației** cu data extrasului.
- Dacă extrasele se importă în Odoo, la **Cont bancă (5121)** selectați **512103 Plăți Nealocate**.
- Apăsați **Marchează Onorat**.

![Plata unui BO emis, cu data, contul și butonul Marchează Onorat](images/ipl_11_plata_bo_emis.png)

Nota BO emis este 403 = 512103. La cecul emis nota este 401 = 512103, sau 401 = 5121 dacă extrasele nu se importă.

## 10. Urmăriți scadențarul

- Deschideți lista instrumentelor.
- Ștergeți filtrul **În portofoliu** ca să vedeți toate instrumentele.

Culorile rândurilor:

- roșu: scadență depășită, refuzat sau protestat;
- portocaliu: scadență în cel mult 5 zile;
- verde: onorat sau andosat;
- gri: anulat.

**Zile scad.** este negativă pentru un instrument depășit. Apare numai pentru instrumentele în portofoliu sau remise.

![Scadențarul, cu zilele până la scadență și stările](images/ipl2_03_scadentar.png)

Verificați zilnic rândurile roșii. Lunar, comparați soldurile conturilor 413, 5112, 5113 și 403 cu instrumentele deschise.

## 11. Alerte și blocarea facturării

Echipa de implementare poate activa alerta zilnică de scadență. Alerta creează o activitate pe instrument.

În **Configurare → Setări** se poate activa **Blochează facturarea partenerilor cu instrumente refuzate**.

Cu opțiunea activă, Odoo refuză confirmarea facturii de client cu mesajul de mai jos.

![Mesajul care blochează confirmarea facturii](images/ipl2_05_blocaj.png)

:::{warning}
După **Protest**, blocarea dispare, chiar dacă banii nu au fost recuperați.
:::

## 12. Corectați un instrument greșit

Datele nu se modifică după **Înregistrează**. Pentru un instrument **În portofoliu** sau **Remis la bancă**:

- Dacă luna este închisă sau declarată, întrebați contabilul înainte de inversare.
- Apăsați **Note** și deschideți fiecare notă.
- Apăsați **Intrare inversă**. În fereastră, verificați data, apoi apăsați **Inversare**.

![Nota instrumentului, cu butonul Intrare inversă](images/ipl2_06_intrare_inversa.png)

- Reveniți pe instrument și apăsați **Anulează**.

![Butonul Anulează pe instrument](images/ipl2_07_anulare.png)

Factura redevine de încasat sau de plată. Creați apoi un instrument nou. Nu folosiți **Resetare la Ciornă** pe note.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| BO sau cambie emisă refuzată la plată. | Apăsați **Marchează Refuzat**. Datoria revine pe furnizor (403 = 401). |
| Furnizorul aplică TVA la încasare. | TVA se deduce la data plății din extras, nu la predarea instrumentului. |
| Cec emis refuzat. | Apăsați **Marchează Refuzat**. Nu se face notă, iar factura rămâne de plată. |
| Instrument **Onorat**, **Andosat** sau **Protestat** greșit. | Cereți contabilului corectarea; instrumentul nu mai are butoane de anulare. |
