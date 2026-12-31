# Creare prezență intrare și ieșire

Vă pontați la intrare și la ieșire din bara de sus a Odoo, din orice aplicație. Nu aveți nevoie de aplicația **Prezențe** sau de terminalul comun (**Mod chioșc**).

## Înainte de a începe

- Utilizatorul dumneavoastră este legat de o fișă de angajat. Vedeți articolul [Creare fișă angajat](../resurse-umane/creare-fisa-angajat.md).
- Aplicația **Prezențe** este instalată.
- În **Prezențe → Configurare → Setări**, opțiunea **Prezențe din Backend** este activă.

Înainte de a activa locația sau fotografiile, informați angajații și consultați sindicatul sau reprezentanții lor. Verificați regulile de protecție a datelor.

## 1. Pontați intrarea

- Conectați-vă în Odoo.
- Apăsați cercul roșu din dreapta sus.
- Apăsați **Check in**.

![Fereastra de pontaj cu cercul roșu și butonul Check in](images/prz_01_widget_intrare.png)

Cercul devine verde.

## 2. Pontați ieșirea

- Apăsați cercul verde.
- Apăsați **Check out**.

![Fereastra de pontaj cu ora intrării, durata curentă și butonul Check out](images/prz_02_widget_iesire.png)

Cercul redevine roșu.

## 3. Verificați pontajul zilei

- Apăsați cercul din dreapta sus.
- Apăsați linia pontajului, ca să vedeți **Intrare** și **Ieșire**.

![Detaliile pontajului, cu ora de intrare și ora de ieșire](images/prz_03_detalii.png)

Fereastra arată intervalele zilei și durata fiecăruia. Eticheta de lângă interval indică tipul de timp.

## 4. Verificați pontajele angajaților

Acest pas este pentru cine administrează prezențele.

- Deschideți **Prezențe → Management → Prezențe**.
- Lista arată implicit numai pontajele de validat. Pentru toate, eliminați filtrul **De validat**.

![Lista de prezențe, cu intrarea, ieșirea și timpul lucrat al lui Mihai Dobre](images/prz_04_lista.png)

## Cazuri speciale

| Situația | Ce se întâmplă sau ce faceți |
|---|---|
| Nu apare cercul din dreapta sus | Verificați legătura dintre utilizator și fișa de angajat. Verificați opțiunea **Prezențe din Backend**. |
| Este activă **Urmărirea dispozitivului și a locației** | Odoo înregistrează locația, adresa IP și datele browserului. Permiteți browserului accesul la locație. |
| Browserul nu poate da locația | Odoo întreabă dacă doriți să continuați fără locație. |
| Este activă **Fă fotografii la înregistrarea sosirii** | Fereastra folosește camera la intrare. Permiteți browserului accesul la cameră. |
| Este activă **Gestionarea pauzei la plecare** | Puteți înregistra durata pauzei după ieșire. |
| Aveți dreptul **Modificare proprie a prezenței** | Puteți corecta, din fereastră, pontajele proprii nevalidate. Dacă firma nu folosește validarea, le puteți corecta pe toate. |

**Proces:** PR0001
