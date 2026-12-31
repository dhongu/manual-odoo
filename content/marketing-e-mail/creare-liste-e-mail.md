# Creare liste e-mail

O listă de e-mail grupează persoanele cărora le trimiteți aceeași corespondență. Acest articol arată cum creați lista și cum adăugați contacte în ea.

Vedeți și [documentația standard Odoo 19](https://www.odoo.com/documentation/19.0/ro/applications/marketing/email_marketing/mailing_lists.html).

## Înainte de a începe

- Aveți acces la aplicația **Marketing E-mail**.
- Adăugați în listă numai persoane care și-au dat acordul să primească mesajele dumneavoastră.

## 1. Deschideți listele de e-mail

- Deschideți **Marketing E-mail → Liste de e-mail → Liste de e-mail**.
- Apăsați **Nou(ă)**.

![Lista de e-mail din Marketing E-mail, cu butonul Nou(ă)](images/mli1_liste.png)

## 2. Creați lista

- În câmpul **Listă de discuții**, introduceți numele, de exemplu „Newsletter clienți Demo”.
- Dacă destinatarii pot gestiona abonarea din pagina lor de preferințe, bifați **Afișează în Preferințe**.
- Salvați cu pictograma de salvare din partea de sus.

![Formularul unei liste noi, cu numele completat și bifa de preferințe](images/mli2_lista_noua.png)

## 3. Adăugați un contact

- Pe fișa listei, apăsați butonul **Destinatari**.
- Apăsați **Nou(ă)**.
- Completați **Numele Contactului** și **Email**. Puteți completa și **Numele companiei**, **Țară** sau **Etichete**.
- În pagina **Abonamente**, verificați că lista apare în coloana **Listă de discuții**.
- Salvați contactul.

![Fișa unui contact de corespondență, cu numele, adresa, lista și pictograma de salvare](images/mli3_contact_nou.png)

## 4. Importați mai multe contacte

- Deschideți lista listelor de e-mail și apăsați **Importă contacte** pe linia listei.
- În **Listă de contacte**, scrieți sau lipiți adresele, câte una pe linie.
- Pentru nume, folosiți forma: "Ana Demo" <ana.demo@example.com>.
- Apăsați **Importă**.

Adresele care sunt deja în listă nu se dublează.

Pentru țară, companie sau alte câmpuri, apăsați **Încarcă un fișier**. Apoi potriviți coloanele fișierului cu câmpurile Odoo.

![Fereastra de import, cu trei adrese lipite, linkul pentru fișier și butonul Importă](images/mli4_importa.png)

## 5. Verificați contactele

- În **Liste de e-mail**, apăsați **Total Contacte** pe linia listei.
- Verificați numele și adresele.

![Lista de e-mail, cu numărul total de contacte](images/mli5_total.png)

## 6. Urmăriți lista

Deschideți lista. Butoanele de sus arată situația ei:

| Buton | Ce arată |
|---|---|
| **Destinatari** | câte contacte are lista |
| **Corespondenta** | câte trimiteri au folosit lista |
| **Rata mesajelor respinse** | procentul de mesaje returnate |
| **Rata dezabonărilor** | procentul de destinatari care s-au dezabonat |
| **Procentul destinatarilor de pe lista neagră** | procentul de destinatari care nu mai primesc nimic |

![Fișa listei, cu butoanele de statistici și butonul Importă contacte](images/mli6_fisa_lista.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Toate adresele există deja în listă. | Odoo anunță „Niciun contact nu a fost importat. Toate adresele de email sunt deja în lista de corespondență.” |
| Aveți peste 5.000 de adrese. | Folosiți **Încarcă un fișier**. |
| Un destinatar s-a dezabonat. | Nu îl adăugați din nou fără un acord nou. |
| Nu mai folosiți lista. | Pe fișa listei, din meniul cu rotiță, selectați **Arhivează**. |

Pentru trimiterea unui mesaj către listă, vedeți [Crearea unui e-mail](crearea-unui-e-mail.md).

**Proces:** MKT001
