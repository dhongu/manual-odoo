# Partajare și drepturi de acces

În **Documente** dați acces la un folder sau la un fișier utilizatorilor interni și contactelor externe.

## Înainte de a începe

- Aveți drept de editare asupra folderului sau fișierului.
- Contactul are o adresă de e-mail.

## 1. Deschideți partajarea

- Deschideți **Documente**, în vizualizarea listă.
- Bifați folderul sau fișierul.
- Apăsați **Partajează**.

![Un folder bifat în listă și butonul Partajează](images/dpa1_partajeaza.png)

## 2. Invitați o persoană

- Scrieți numele sau adresa de e-mail în **Adăugați persoane sau adrese de e-mail**.
- La **Rol**, alegeți **Telespectator** (doar vede) sau **Editor** (poate modifica).
- Decideți dacă **Notificare** rămâne activă.
- Apăsați **Partajează**.

:::{note}
Cu **Notificare** activă, Odoo trimite un e-mail persoanei când apăsați **Partajează**.
:::

![Invitarea unui contact, cu rolul, notificarea dezactivată și butonul Partajează](images/dpa2_invitatie.png)

Accesul dat pe folder se aplică și fișierelor din folder.

## 3. Activați accesul pentru persoane externe

Dacă persoana nu este utilizator al bazei, la următoarea deschidere Odoo afișează un avertisment. Partajarea externă este dezactivată, deci persoana nu are încă acces.

- Deschideți din nou **Partajează**.
- Apăsați **Activează accesul și salvează**.

![Avertismentul despre partajarea externă dezactivată, cu linkul de activare](images/dpa3_extern.png)

Odoo setează **Acces prin link** pe **Telespectator** și **Descoperibil** pe **Nu**.

:::{important}
După activare, oricine are linkul vede fișierele, fără cont și fără parolă. Persoana care primește linkul îl poate trimite mai departe.
:::

## 4. Verificați accesul general

- La **Persoane cu acces**, schimbați rolul dacă este nevoie.
- La **Utilizatori interni**, alegeți **Telespectator**, **Editor** sau **Fără**. Regula se aplică celor care nu sunt în listă.
- La **Acces prin link**, alegeți **Fără**, **Telespectator** sau **Editor**.
- Apăsați **Copiază linkuri** pentru a trimite adresa persoanei.
- Dacă ați modificat ceva, apăsați **Salvează**. Altfel apăsați **Finalizat**.

![Accesul general, cu utilizatorii interni, accesul prin link și butoanele Finalizat și Copiază linkuri](images/dpa4_acces.png)

Așa arată un folder partajat, deschis fără autentificare. Vizitatorul poate descărca fișierele.

![Pagina publică a folderului partajat, cu fișierele și butonul Descarcă tot](images/dpa5_link_public.png)

Când partajarea nu mai este necesară, alegeți **Fără** la **Acces prin link** și salvați. Linkul nu mai funcționează.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Accesul trebuie să expire singur. | La persoana din listă, folosiți **Setează data expirării**. |
| Vreți să retrageți accesul unei persoane. | La persoana din listă, folosiți **Eliminare membru**, apoi salvați. |

**Proces:** DC003
