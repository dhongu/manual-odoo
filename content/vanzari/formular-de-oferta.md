# Formular de ofertă

Un formular de ofertă este un șablon pentru ofertele care se repetă. Șablonul păstrează produsele, termenii, valabilitatea și paginile de antet și de subsol. În Odoo, formularul se numește șablon de ofertă.

Documentul tipărit și trimiterea lui sunt descrise în articolul [Formular de ofertă - tipărire și trimitere](formular-de-oferta-tiparire.md).

## Înainte de a începe

- Aveți aplicația **Vânzări** instalată.
- Pentru meniul **Configurare**, aveți drept de administrator în **Vânzări**.

## 1. Creați șablonul

- Deschideți **Vânzări → Configurare → Comenzi de vânzare → Șabloane**.
- Apăsați **Nou(ă)**.
- Completați numele în câmpul **Șablon**.
- La **Tip**, lăsați **Ofertă**. Tipul **Secțiune** este pentru blocuri de linii refolosite în interiorul unei oferte.

![Lista Șabloane, cu butonul Nou(ă)](images/fo_01_lista_sabloane.png)

Dacă bifați **Partajează**, puteți limita șablonul în câmpul **Echipa de vânzări**.

## 2. Adăugați liniile

Faceți acest pas dacă șablonul folosește aceleași produse sau servicii.

- În pagina **Linii**, apăsați **Adăugați un produs**.
- Alegeți produsul și completați cantitatea.
- Pentru structură, apăsați **Adaugă o secțiune** sau **Adaugă o notă**.

![Șablonul de ofertă cu pagina Linii completată cu secțiuni, produse și o notă](images/fo_02_sablon_linii.png)

## 3. Scrieți termenii și condițiile

- Deschideți pagina **Termeni & Condiții**.
- Scrieți textul sau adăugați linkul către condițiile dumneavoastră.

Textul din șablon înlocuiește termenii ofertei. Dacă pagina este goală, oferta își păstrează termenii.

![Pagina Termeni & Condiții a șablonului, cu textul completat](images/fo_03_sablon_termeni.png)

## 4. Completați setările

Deschideți pagina **Setări** și completați câmpurile de care aveți nevoie:

| Câmp | Ce face |
|---|---|
| **Valabilitate ofertă** | Numărul de zile din care Odoo calculează data de expirare. Cu 0, se aplică valabilitatea implicită a companiei. |
| **Semnătură online** | Cere clientului să semneze oferta online. |
| **Plată în avans** | Procentul pe care clientul îl plătește online ca să confirme oferta. |
| **Mail de confirmare** | Mesajul pe care Odoo îl trimite la confirmarea comenzii. |
| **Jurnal** | Jurnalul de vânzări pentru facturile din aceste oferte. Completați-l doar dacă vreți un jurnal separat. |

Dacă **Mail de confirmare** este gol și confirmați comanda din Odoo, Odoo nu trimite niciun e-mail. La confirmarea online, clientul primește mesajul standard de confirmare.

Salvați șablonul.

![Pagina Setări a șablonului, cu Valabilitate ofertă, Semnătură online și Plată în avans](images/fo_04_sablon_setari.png)

## 5. Adăugați antetele și subsolurile

Antetele și subsolurile sunt fișiere PDF pe care Odoo le adaugă înaintea și după ofertă.

Încărcați întâi fișierele:

- Deschideți **Vânzări → Configurare → Comenzi de vânzare → Antete/Subsoluri**.
- Apăsați **Încărcare** și alegeți un fișier PDF.
- Deschideți documentul și alegeți la **Tip document** valoarea **Antet** sau **Subsol**.
- Dacă documentul intră singur în ofertele noi, bifați **Adăugat implicit**.

![Lista Antete/Subsoluri, cu butonul Încărcare și un antet și un subsol](images/fo_05_antete_subsoluri.png)

Legați apoi documentele de șablon:

- Deschideți șablonul salvat și pagina **Constructor de cotații**.
- Apăsați **Adaugăți Antete și subsoluri**, bifați documentele și apăsați **Selectează**.

Un document legat de un șablon apare doar în ofertele care folosesc acel șablon. Un document fără șablon apare în toate ofertele.

![Pagina Constructor de cotații a șablonului, cu antetul și subsolul legate](images/fo_06_sablon_constructor.png)

## 6. Folosiți șablonul într-o ofertă

- Deschideți **Vânzări** și apăsați **Nou(ă)**.
- Alegeți clientul.
- Deschideți pagina **Alte informații** și alegeți șablonul în câmpul **Șablon**.

Odoo completează liniile, termenii, data de expirare și condițiile de confirmare din șablon.

![Oferta cu câmpul Șablon completat în pagina Alte informații](images/fo_07_oferta_cu_sablon.png)

:::{important}
Alegerea șablonului înlocuiește liniile deja introduse în ofertă. Alegeți șablonul înainte de a adăuga linii.
:::

## 7. Alegeți antetul și subsolul ofertei

- Deschideți pagina **Constructor de cotații** a ofertei.
- La **Antet** și **Subsol**, apăsați pe numele documentelor pe care le vreți.

Odoo selectează singur documentele bifate **Adăugat implicit**, dacă sunt legate de șablonul ales sau nu sunt legate de niciun șablon. Pagina apare doar după alegerea clientului și dacă există documente disponibile.

![Pagina Constructor de cotații a ofertei, cu antetul și subsolul selectate](images/fo_08_oferta_constructor.png)

Trimiteți oferta după pașii din articolul [Formular de ofertă - tipărire și trimitere](formular-de-oferta-tiparire.md).

## Cazuri speciale

- **Șablon dintr-o ofertă existentă.** Administratorul de vânzări poate deschide meniul ⋮ al ofertei și apăsa **Salvează ca șablon**.
- **Șablonul nu se mai poate schimba.** După confirmarea sau anularea comenzii, câmpul **Șablon** este blocat.
- **Fișier refuzat.** Antetele și subsolurile acceptă doar fișiere PDF.

**Proces:** VZ009
