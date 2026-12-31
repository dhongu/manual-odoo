# Creare liste e-mail

O listă de e-mail grupează persoanele cărora le trimiteți aceeași corespondență. Acest articol arată cum creați lista și cum adăugați contacte în ea.

Vedeți și [documentația standard Odoo 20](https://www.odoo.com/documentation/20.0/ro/applications/marketing/email_marketing/mailing_lists.html).

## Înainte de a începe

- Aveți acces la aplicația **Marketing E-mail**.
- Adăugați în listă numai persoane care și-au dat acordul să primească mesajele dumneavoastră.

## 1. Deschideți listele de e-mail

- Deschideți **Marketing E-mail → Destinatari → Liste de e-mail**.
- Apăsați **Nou(ă)**.

![Lista de e-mail din Marketing E-mail, cu butonul Nou(ă)](images/mli_01_liste_de_email.png)

## 2. Creați lista

- În câmpul **Nume listă**, introduceți numele listei, de exemplu „Newsletter clienți Demo”.
- Dacă destinatarii pot gestiona abonarea la listă din pagina lor de preferințe, activați **Afișează în Preferințe**.
- Apăsați **Creează o listă de e-mail**.

Odoo deschide contactele listei noi.

![Fereastra de creare a listei, cu numele completat, comutatorul de preferințe și butonul de creare](images/mli_02_creare_lista.png)

## 3. Adăugați un contact

- În contactele listei, apăsați **Nou(ă)**.
- Completați **Numele Contactului** și **Email**. Puteți completa și **Numele companiei**, **Țară** sau **Etichete**.
- În pagina **Abonamente**, verificați că lista apare în coloana **Listă de discuții**.
- Salvați contactul cu pictograma de salvare din partea de sus.

![Fișa unui contact de corespondență, cu numele, adresa, lista și pictograma de salvare](images/mli_03_contact_nou.png)

## 4. Importați mai multe contacte

- Deschideți **Destinatari → Liste de e-mail** și apăsați **Importă contacte** pe linia listei.
- În **Listă de contacte**, scrieți sau lipiți adresele, câte una pe linie.
- Pentru nume, folosiți forma: "Mihai Demo" <mihai@client-demo.example>.
- Apăsați **Importă**.

Odoo anunță câte contacte a importat și nu dublează adresele care există deja în listă.

Pentru țară, companie sau alte câmpuri, apăsați **Încarcă un fișier**. Apoi potriviți coloanele fișierului cu câmpurile Odoo.

![Fereastra de import, cu trei adrese lipite, linkul pentru fișier și butonul Importă](images/mli_04_importa_contacte.png)

## 5. Verificați contactele

- În **Liste de e-mail**, apăsați pe numărul de lângă **Total Contacte**.
- Verificați numele și adresele din listă.
- Din aceeași pagină, butoanele **Lipiți** și **Încărcare** adaugă alte contacte.

![Contactele listei, cu butoanele Lipiți și Încărcare](images/mli_05_contactele_listei.png)

## 6. Urmăriți lista

- Pe linia listei, apăsați meniul ⋮ și selectați **Editare**.

Butoanele de sus arată situația listei:

| Buton | Ce arată |
|---|---|
| **Destinatari** | câte contacte are lista |
| **Corespondenta** | câte trimiteri au folosit lista |
| **% de respingere** | procentul de mesaje returnate |
| **% Renunțare** | procentul de destinatari care s-au dezabonat |
| **% Listă neagră** | procentul de destinatari care nu mai primesc nimic |

![Fișa listei, cu butoanele de statistici, butonul Importă contacte și comutatorul de preferințe](images/mli_06_fisa_listei.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Adresa există deja în listă. | Odoo nu creează un al doilea contact. |
| Aveți peste 5.000 de adrese. | Folosiți **Încarcă un fișier**. |
| Un destinatar s-a dezabonat. | Nu îl adăugați din nou fără un acord nou. |
| Nu mai folosiți lista. | În meniul ⋮, selectați **Arhivează**. |

Pentru trimiterea unui mesaj către listă, vedeți [Crearea unui e-mail](crearea-unui-e-mail.md).

**Proces:** MKT001
