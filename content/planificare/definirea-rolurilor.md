# Definirea rolurilor

Un rol arată ce face o resursă într-o tură, de exemplu bucătar, barman, ospătar sau tehnician. Definiți rolurile înainte de a planifica turele.

## Înainte de a începe

- Aplicația **Planificare** este instalată.
- Aveți drept de administrator în **Planificare**.
- Angajații există în Odoo.

## 1. Deschideți lista de roluri

- Deschideți **Planificare → Configurare → Roluri**.

![Meniul Configurare din Planificare, cu opțiunea Roluri](images/rol_01_meniu_roluri.png)

## 2. Creați rolul

- Apăsați **Nou(ă)**.

![Lista de roluri, cu butonul Nou(ă)](images/rol_03_buton_nou.png)

## 3. Completați numele și resursele

Odoo adaugă un rând nou direct în listă.

- În coloana **Nume**, completați numele rolului.
- În coloana **Resurse**, selectați angajații care pot îndeplini rolul.
- Apăsați **Salvează**.

![Rândul rolului Barman, cu doi angajați în coloana Resurse](images/rol_02_rol_nou.png)

Resursele pot fi angajați sau materiale, de exemplu o sală sau un utilaj. Materialele se definesc în **Configurare → Materiale**.

## 4. Verificați setările angajatului

Toți angajații pot primi ture. Pentru a modifica setările unui angajat, deschideți **Planificare → Configurare → Angajați** și selectați angajatul.

- În pagina **Setări**, la secțiunea **Planificare**, verificați **Roluri** și **Rol implicit**.

![Pagina Setări a angajatului, cu rolurile și rolul implicit](images/rol_04_angajat_setari.png)

- În pagina **Stat de plată**, verificați **Program de lucru**. Odoo folosește programul când calculează orele unei ture.

![Pagina Stat de plată a angajatului, cu programul de lucru](images/rol_05_angajat_program.png)

:::{tip}
Dacă angajatul este tehnician pe teren, completați și **Serviciu de facturat**. Odoo folosește acest serviciu când facturează orele lui.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La salvarea unei ture apare un avertisment că resursa nu are rolul cerut. | Adăugați rolul în **Roluri** pe fișa angajatului sau alegeți altă resursă. |
| Aveți nevoie de aceeași listă de roluri pentru servicii pe teren. | Folosiți aceleași roluri. Rolul **Tehnician** este folosit de intervențiile pe teren. |

**Proces:** Plan0001
