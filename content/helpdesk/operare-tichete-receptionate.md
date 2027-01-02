# Operare tichete recepționate

Acest articol arată cum preluați un tichet, îl rezolvați și, dacă este cazul, îl trimiteți la teren sau la vânzări.

## Înainte de a începe

- Aveți drepturi de utilizator în **Serviciu de asistenta tehnica**.
- Butonul **Plan de intervenție** apare numai cu opțiunea **Munca de teren** activată pe echipă și cu drepturi de planificare.
- Transformarea în oportunitate apare numai dacă aveți instalată legătura cu **CRM**.

## 1. Găsiți tichetele neatribuite

- Deschideți **Serviciu de asistenta tehnica → Tichete → Toate tichetele**.
- Căutați rândurile cu **Atribuit lui** gol.
- Deschideți tichetul.

Implicit, filtrul **Afișare** ascunde tichetele din etapele pliate, de exemplu cele închise.

![Lista de tichete cu un tichet neatribuit](images/opt_01_neatribuit.png)

## 2. Preluați tichetul

- La **Atribuit lui**, alegeți persoana.
- Ajustați **Prioritate** și **Etichete**, dacă este cazul.
- Salvați.

![Persoana atribuită, prioritatea și etichetele](images/opt_02_atribuire.png)

## 3. Actualizați etapa și comunicați

- Apăsați etapa dorită în bara de etape.
- Pentru client, apăsați **Trimiteți un mesaj**. Mesajul pleacă prin e-mail.
- Pentru colegi, apăsați **Scrie notă**. Clientul nu vede nota.

![Bara de etape și butoanele de mesaj și notă](images/opt_03_etapa_mesaj.png)

:::{note}
Unele etape trimit un e-mail automat la mutare.
:::

## 4. Planificați o intervenție

- Pe tichet, apăsați **Plan de intervenție**. Se deschide planificarea.
- Apăsați **Nou(ă)**.

![Butonul Plan de intervenție](images/opt_04_plan_interventie.png)

- La **Resurse**, alegeți tehnicianul.
- La **Dată**, stabiliți intervalul.
- Apăsați **Salvează**.

:::{important}
**Publică** anunță tehnicianul despre intervenție. Folosiți-l când programarea este sigură.
:::

![Fereastra Adaugă schimb pentru intervenție](images/opt_05_schimb.png)

Pe tichet apare butonul **Ture**. El deschide intervențiile planificate și arată câte sunt efectuate.

![Butonul Ture de pe tichet](images/opt_06_buton_ture.png)

## 5. Transformați tichetul în oportunitate

Dacă cererea ține de vânzări, trimiteți-o la CRM.

- Pe tichet, apăsați pictograma ⋮ și alegeți **Transformă în oportunitate/pistă**.

![Meniul de acțiuni al tichetului](images/opt_07_actiuni.png)

- Alegeți cum legați clientul.
- Completați **Echipa de vânzări** și **Agent de vânzări**.
- Apăsați **Transformă în oportunitate**.

![Fereastra de transformare în oportunitate](images/opt_08_transformare.png)

Odoo creează oportunitatea și mută acolo conversația și atașamentele. Tichetul se arhivează.

![Oportunitatea creată din tichet](images/opt_09_oportunitate.png)

Dacă firma folosește piste în CRM, Odoo creează o pistă în locul oportunității.

## 6. Urmăriți imaginea de ansamblu

- Deschideți **Imagine de ansamblu**.
- În **Tichetele mele** vedeți tichetele deschise, pe cele cu prioritate și pe cele eșuate.
- Pe cardul echipei vedeți **Deschis**, **Neatribuit**, **Urgent** și **Eșuat**.

„Eșuat” înseamnă că termenul SLA nu a fost respectat.

![Imaginea de ansamblu a echipelor](images/opt_10_imagine_ansamblu.png)

Lista tichetelor dumneavoastră este în **Tichete → Tichetele mele**. Pentru a vedea și tichetele închise, ștergeți filtrul **Afișare**.

**Proces:** HP005
