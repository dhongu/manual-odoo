# Creare sarcini de service pe teren

O sarcină de teren este o intervenție la client. O puteți crea manual sau automat, dintr-o comandă de vânzare.

## Înainte de a începe

- Aplicația **Munca de teren** este instalată.
- Tehnicianul are utilizator în Odoo.
- Clientul există în Odoo.

## 1. Creați sarcina manual

- Deschideți **Munca de teren → Sarcini → Sarcini**.
- Apăsați **Nou(ă)**.

![Lista de sarcini de teren, cu butonul Nou(ă) încadrat](images/tsa_01_sarcini.png)

## 2. Completați sarcina

- Scrieți titlul sarcinii.
- La **Alocați**, selectați unul sau mai mulți tehnicieni.
- La **Client**, selectați clientul.
- La **Dată planificată**, alegeți ziua și intervalul orar.
- În pagina **Descriere**, scrieți detaliile necesare tehnicianului.
- Salvați sarcina.

![Sarcină nouă cu titlul, tehnicianul, clientul, data și descrierea încadrate](images/tsa_02_sarcina_noua.png)

## 3. Pregătiți fișa de lucru (opțional)

Fișa de lucru îl ajută pe tehnician să raporteze lucrarea la fața locului.

- Deschideți **Munca de teren → Configurare → Șablone Foaie de lucru**.
- Apăsați **Nou(ă)** și completați numele.
- Apăsați **Proiectare Șablon** și adăugați câmpurile.

![Lista de șabloane de fișă de lucru, cu butoanele Nou(ă) și Proiectare Șablon încadrate](images/tsa_07_sablon_fisa_de_lucru.png)

Configurarea mai complexă a fișei o face de regulă echipa de implementare.

## 4. Creați sarcina dintr-o comandă de vânzare

Configurați o singură dată serviciul:

- Deschideți **Munca de teren → Configurare → Produse** și selectați serviciul.
- La **Tip produs**, alegeți **Serviciu**.
- La **Creează la comandă**, alegeți **Sarcină**.
- La **Proiect**, alegeți **Munca de teren**.

![Fișa serviciului, cu tipul, crearea sarcinii și proiectul încadrate](images/tsa_03_produs_serviciu.png)

Apoi, pentru fiecare lucrare:

- Creați oferta cu serviciul.
- Apăsați **Confirmă**. Odoo creează sarcina.

![Oferta cu serviciul și butonul Confirmă încadrat](images/tsa_04_comanda_confirmare.png)

- Pe comandă, apăsați butonul **Sarcini** și deschideți sarcina.

![Comanda confirmată, cu butonul Sarcini încadrat](images/tsa_05_comanda_sarcini.png)

- Completați **Alocați** și **Dată planificată**. Odoo nu le completează automat.

![Sarcina creată din comandă, cu tehnicianul și data necompletate](images/tsa_06_sarcina_din_comanda.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Tehnicianul nu vede sarcina. | Verificați **Alocați** și **Dată planificată**. Lista lui arată implicit sarcinile de azi și viitoare. |
| Sarcina vine dintr-un tichet. | Folosiți **Plan de intervenție** de pe tichet. |
| Lucrarea este în garanție. | Bifați **Sub garanție?** înainte de finalizare. Odoo pune prețul 0 pe comandă. Costul pieselor rămâne cheltuiala firmei. |

**Proces:** FS001
