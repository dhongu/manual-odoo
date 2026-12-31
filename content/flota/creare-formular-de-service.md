# Creare formular de service

Înregistrați lucrările de întreținere și reparațiile vehiculelor. Puteți nota lucrări făcute sau programate.

Documentația standard Odoo: <https://www.odoo.com/documentation/20.0/ro/applications/hr/fleet/service.html>

## Înainte de a începe

- Vehiculul există. Vedeți [Crearea unui nou vehicul](crearea-unui-nou-vehicul.md).

## 1. Creați serviciul

- Deschideți **Flotă → Flotă → Servicii**.
- Apăsați **Nou(ă)**.

![Lista de servicii, cu meniul Flotă și butonul Nou(ă)](images/fse_01_servicii.png)

## 2. Completați formularul

- Completați **Descriere**.
- Selectați **Tipul de serviciu** sau scrieți unul nou și alegeți **Creează**.
- La **Dată**, alegeți data lucrării, făcute sau programate.
- La **Cost**, introduceți suma, dacă o știți.
- Selectați **Furnizor** și **Vehicul**. Odoo completează **Șofer**, iar dumneavoastră îl puteți schimba.
- Completați **Valoarea kilometrajului** de la data lucrării.
- Salvați cu pictograma în formă de nor, de lângă titlu.

![Formularul de service completat, cu pictograma de salvare](images/fse_02_formular.png)

Formularul nu generează nicio notă contabilă. Cheltuiala se contabilizează prin factura furnizorului.

## 3. Urmăriți etapa

Din bara de etape, alegeți **Nou(ă)**, **În execuție**, **Efectuat** sau **Anulat**.

## 4. Vedeți serviciile

- Deschideți **Flotă → Flotă → Servicii**.
- Lista grupează serviciile pe tip și arată costul total.

![Lista de servicii cu lucrarea înregistrată pentru vehiculul DEMO-001](images/fse_03_lista.png)

Pe fișa vehiculului, butonul **Servicii** arată lucrările acelui vehicul.

**Proces:** FLT004
