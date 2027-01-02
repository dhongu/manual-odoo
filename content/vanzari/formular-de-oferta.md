# Formular de ofertă

Un formular de ofertă este un șablon pentru ofertele care se repetă. Șablonul păstrează produsele, termenii, valabilitatea și paginile de antet și de subsol.

Documentul tipărit și trimiterea lui sunt în articolul [Formular de ofertă - tipărire și trimitere](formular-de-oferta-tiparire.md).

## Înainte de a începe

- Aveți drept de administrator în **Vânzări** pentru meniul **Configurare**.
- În **Vânzări → Configurare → Setări**, opțiunea **Șabloane de ofertă** este bifată.

## 1. Creați șablonul

- Deschideți **Vânzări → Configurare → Comenzi de vânzare → Șabloane de ofertă**.
- Apăsați **Nou(ă)**.

![Lista șabloanelor de ofertă, cu butonul Nou(ă) încadrat](images/vz009_01_sabloane.png)

- Completați numele în câmpul **Formular ofertă**.
- Completați **Valabilitate ofertă**, în zile.
- În pagina **Linii**, apăsați **Adăugați un produs** și completați cantitatea.

![Șablonul de ofertă, cu numele și linia de produs încadrate](images/vz009_02_sablon.png)

Pentru structură, apăsați **Adaugă o secțiune** sau **Adaugă o notă**. În pagina **Termeni & Condiții**, scrieți textul care apare pe ofertă.

| Câmp | Ce face |
|---|---|
| **Mail de confirmare** | Mesajul trimis la confirmarea comenzii. |
| **Jurnal de facturare** | Jurnalul facturilor din aceste oferte. Completați-l doar pentru un jurnal separat. |
| **Semnătură online** | Clientul semnează oferta online. |
| **Plata online** | Clientul plătește online ca să confirme. |

## 2. Adăugați antetele și subsolurile

Antetele și subsolurile sunt fișiere PDF pe care Odoo le adaugă înaintea și după ofertă.

- Încărcați fișierele din **Vânzări → Configurare → Comenzi de vânzare → Antete/Subsoluri**.
- La fiecare document, alegeți **Tip document**: **Antet** sau **Subsol**.
- Deschideți șablonul, pagina **Constructor de cotații**, și adăugați documentele.

![Pagina Constructor de cotații a șablonului, cu antetul și subsolul](images/vz009_03_constructor.png)

## 3. Folosiți șablonul într-o ofertă

- În **Vânzări**, apăsați **Nou(ă)** și selectați clientul.
- Deschideți pagina **Alte informații** și selectați șablonul în **Formular ofertă**.

![Oferta nouă, cu câmpul Formular ofertă încadrat](images/vz009_04_alegere.png)

:::{important}
Selectarea șablonului înlocuiește liniile deja introduse. Alegeți șablonul înainte de a adăuga linii.
:::

Odoo completează liniile, termenii și data de expirare.

![Oferta completată din șablon, cu liniile încadrate](images/vz009_05_oferta.png)

- Deschideți pagina **Constructor de cotații** și selectați antetul și subsolul.

![Pagina Constructor de cotații a ofertei, cu antetul și subsolul selectate](images/vz009_06_antet.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Vreți un șablon dintr-o ofertă existentă. | Administratorul de vânzări poate folosi meniul de acțiuni al ofertei. |
| Câmpul șablonului nu se mai schimbă. | După confirmarea comenzii, câmpul este blocat. |
| Fișierul este refuzat. | Antetele și subsolurile acceptă doar fișiere PDF. |

**Proces:** VZ009
