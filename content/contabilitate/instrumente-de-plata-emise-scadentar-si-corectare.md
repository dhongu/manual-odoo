# Instrumente de plată: cecuri și bilete la ordin emise, scadențar și corectare

Continuare la [Instrumente de plată: cecuri, bilete la ordin și cambii](instrumente-de-plata-cecuri-bilete-la-ordin-si-cambii.md).

## 9. Emiteți un BO sau o cambie

- În **Instrumente de Plată**, apăsați **Nou(ă)**.
- La **Tip instrument** ①, selectați **Bilet la ordin de plătit (403)** sau **Cambie de plătit (403)**.
- Completați furnizorul ②, valoarea ③, scadența ④, data emisiunii ⑤ și factura acoperită ⑥.
- La **Data operației** ⑦, completați data predării. Apăsați **Înregistrează** ⑧.

![BO emis către furnizor, cu factura acoperită](images/ipl_10_bo_emis.png)

Nota este 401 = 403, iar factura furnizorului apare **Plătit**.

Un cec emis (**Cec emis**) se completează la fel. El nu face notă la înregistrare, iar factura rămâne de plată.

## 10. Marcați plata la scadență

Faceți pasul după ce plata apare în extras.

- Completați **Data operației** cu data extrasului.
- Dacă extrasele se importă în Odoo, la **Cont bancă (5121)** selectați **512103 Plăți Nealocate**. Altfel, selectați contul băncii dumneavoastră, de exemplu 512101.
- Apăsați **Marchează Onorat**.

![Plata unui BO emis, cu data, contul și butonul Marchează Onorat](images/ipl_11_plata_bo_emis.png)

Nota BO emis este 403 = 512103. La cecul emis nota este 401 = 512103, sau 401 = 512101 dacă extrasele nu se importă și alegeți contul băncii.

## 11. Urmăriți scadențarul

- Deschideți lista instrumentelor.
- Din căutare ①, ștergeți filtrul **În portofoliu** ca să vedeți toate instrumentele.

Culorile rândurilor:

- roșu: scadență depășită, onorat parțial, refuzat sau protestat;
- portocaliu: scadență în cel mult 5 zile;
- verde: onorat sau andosat;
- gri: anulat.

**Zile scad.** ② este negativă pentru un instrument depășit. Apare numai pentru instrumentele în portofoliu sau remise.

![Scadențarul, cu zilele până la scadență și stările](images/ipl2_03_scadentar.png)

Verificați zilnic rândurile roșii. Lunar, comparați soldurile conturilor 413, 5112, 5113 și 403 cu instrumentele deschise.

## 12. Alerte și blocarea facturării

Echipa de implementare poate activa alerta zilnică de scadență. Alerta creează o activitate pe instrument.

În **Configurare → Setări** se poate activa **Blochează partenerii cu instrumente refuzate**.

Cu opțiunea activă, Odoo refuză confirmarea facturii de client cu mesajul de mai jos. Blocarea se aplică și după o decontare parțială.

![Mesajul care blochează confirmarea facturii](images/ipl2_05_blocaj.png)

:::{warning}
După **Protest**, blocarea dispare, chiar dacă banii nu au fost recuperați.
:::

## 13. Corectați un instrument greșit

Datele nu se modifică după **Înregistrează**. Pentru un instrument **În portofoliu** sau **Remis la bancă**:

- Dacă luna este închisă sau declarată, stabiliți întâi, prin politica contabilă, data stornării.
- Apăsați **Note** și deschideți fiecare notă.
- Apăsați **Intrare inversă**.

![Nota instrumentului, cu butonul Intrare inversă](images/ipl2_06_intrare_inversa.png)

- În fereastră, verificați **Data stornării** ①. Odoo propune ziua curentă.
- Apăsați **Inversare** ②.

![Fereastra de stornare, cu data stornării și butonul Inversare](images/ipl2_08_inversare.png)

- Reveniți pe instrument și apăsați **Anulează**.

![Butonul Anulează pe instrument](images/ipl2_07_anulare.png)

Dacă omiteți inversarea, Odoo refuză anularea și vă cere întâi stornarea notelor.

Factura redevine de încasat sau de plată. Creați apoi un instrument nou. Nu folosiți **Resetare la Ciornă** pe note.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| BO sau cambie emisă refuzată la plată. | Apăsați **Marchează Refuzat**. Datoria revine pe furnizor (403 = 401). |
| Furnizorul aplică TVA la încasare. | TVA se deduce la data plății din extras, nu la predarea instrumentului. Dacă ați andosat un instrument primit, TVA se deduce la data andosării. Păstrați copia. |
| Cec emis refuzat. | Apăsați **Marchează Refuzat**. Nu se face notă, iar factura rămâne de plată. |
| Instrument **Onorat**, **Onorat parțial**, **Andosat** sau **Protestat** greșit. | Instrumentul nu mai are butoane de anulare. Corectați prin note manuale, stabilite prin politica contabilă. |
