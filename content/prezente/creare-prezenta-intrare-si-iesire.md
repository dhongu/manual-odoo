# Creare prezență intrare și ieșire

Vă pontați la intrare și la ieșire din bara de sus a Odoo, din orice aplicație. Nu aveți nevoie de aplicația **Prezențe** sau de terminalul comun (**Mod chioșc**).

## Înainte de a începe

- Utilizatorul dumneavoastră este legat de o fișă de angajat. Vedeți articolul [Creare fișă angajat](../resurse-umane/creare-fisa-angajat.md).
- Aplicația **Prezențe** este instalată.
- În **Prezențe → Configurare → Setări**, opțiunea **Prezențe din Backend** este activă.

Înainte de a activa urmărirea locației, informați angajații și consultați sindicatul sau reprezentanții lor. Verificați regulile de protecție a datelor.

## 1. Pontați intrarea

- Conectați-vă în Odoo.
- Apăsați cercul roșu din dreapta sus.
- Apăsați **Înregistrează intrarea**.

![Fereastra de pontaj cu cercul roșu și butonul Înregistrează intrarea](images/prz_01_widget_intrare.png)

Cercul devine verde.

## 2. Pontați ieșirea

- Apăsați cercul verde.
- Apăsați **Check out**.

![Fereastra de pontaj cu ora intrării, durata curentă și butonul Check out](images/prz_02_widget_iesire.png)

Cercul redevine roșu.

## 3. Verificați totalul zilei

- Apăsați cercul din dreapta sus.
- Citiți **Total astăzi**.

![Fereastra de pontaj cu totalul zilei de 4 ore și 30 de minute](images/prz_03_detalii.png)

Totalul apare după ce aveți cel puțin două intervale în aceeași zi.

## 4. Verificați pontajele angajaților

Acest pas este pentru cine administrează prezențele.

- Deschideți **Prezențe → Management**.
- Lista arată implicit numai pontajele de aprobat. Pentru toate, eliminați filtrul **De aprobat**.

![Lista de prezențe cu filtrul De aprobat activ](images/prz_04_filtru.png)

![Lista completă de prezențe, cu intrarea, ieșirea și timpul lucrat](images/prz_05_lista.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Nu apare cercul din dreapta sus | Verificați legătura dintre utilizator și fișa de angajat. Verificați opțiunea **Prezențe din Backend**. |
| Este activă **Urmărirea dispozitivului și a locației** | Odoo înregistrează locația, adresa IP și datele browserului. Permiteți browserului accesul la locație. |
| Este activă **Ieșire automată** | Odoo închide pontajul după programul de lucru, cu o toleranță. |

**Proces:** PR0001
