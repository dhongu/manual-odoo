# Formular de ofertă - tipărire și trimitere

Acest articol descrie ce conține oferta tipărită, cum o tipăriți și cum o trimiteți. Șablonul este descris în articolul [Formular de ofertă](formular-de-oferta.md).

## Înainte de a începe

- Aveți o ofertă cu client și cel puțin o linie.
- Opțiunile românești și proformele există dacă firma are instalat formularul românesc de ofertă.

## 1. Ce conține oferta tipărită

- antetul companiei, blocul **Companie** și blocul **Client**;
- titlul **Ofertă #** sau, după confirmare, **Comandă #**;
- data ofertei, data de expirare și agentul de vânzări;
- liniile, cu numărul liniei, imaginea produsului, cantitatea, prețul, reducerea, taxele și suma;
- totalurile, termenii și condițiile.

Dacă termenul de plată are exact două linii cu scadențe diferite, sub text apar rândurile **Transa** și **Valoare**.

![Oferta tipărită, cu numerotarea liniilor, imaginile produselor și tranșele](images/vz009_07_oferta_pdf.png)

## 2. Tipăriți și trimiteți oferta

- Deschideți oferta și apăsați **Tipăriți**.
- Pentru e-mail, apăsați **Trimite**, verificați destinatarul și textul, apoi trimiteți.

Oferta trece în starea **Ofertă trimisă**. Pentru pagina clientului din portal, apăsați **Previzualizare**.

## 3. Configurați documentul

- Deschideți **Vânzări → Configurare → Setări**.

![Setările de vânzări, cu opțiunile documentului de ofertă](images/vz009_10_setari.png)

Unele opțiuni au numele în engleză:

| Opțiune | Implicit | Efect pe PDF |
|---|---|---|
| **Counter sale order** | bifată | Numerotează liniile de produs. |
| **Include imaginea** | bifată | Coloană cu imaginea produsului. |
| **Exclude product name from description** | nebifată | Tipărește doar descrierea liniei. |
| **Make description smaller** | nebifată | Descrierea apare mai mică, sub denumire. |
| **Show Total Amount with Taxes on SO** | nebifată | Coloane cu TVA și total cu TVA pe linie. |
| **Show Lead Time on SO** | nebifată | Coloana cu termenul de livrare. |

## 4. Tipăriți proforma de avans

- Selectați **Termene plată** pe ofertă.
- Din meniul de acțiuni al ofertei, deschideți **Tipăriți → Proforma inițială**.

![Meniul Tipăriți, cu Proforma inițială și Proforma finală încadrate](images/vz009_11_meniu.png)

Proforma conține linia de avans, lista produselor, totalul comenzii și suma **De plată**. Odoo calculează avansul după prima linie a termenului de plată.

![Proforma inițială, cu avansul de 30 la sută](images/vz009_08_proforma_initiala.png)

Fără termen de plată, proforma arată 100% din comandă.

## 5. Tipăriți proforma finală

- Din meniul de acțiuni, deschideți **Tipăriți → Proforma finală**.

![Proforma finală, cu soldul de 70 la sută](images/vz009_09_proforma_finala.png)

Numărul documentului are sufixul **/2**. Fără urmărirea plăților pe comenzi, suma este totalul minus prima linie a termenului de plată. Cu această urmărire, se scade încasarea.

:::{important}
Fără urmărirea plăților, documentul presupune că avansul a fost încasat. Verificați încasarea înainte de trimitere.
:::

Proforma nu este factură și nu se înregistrează în contabilitate. După ce clientul plătește, emiteți factura de avans cel târziu în 15 ale lunii următoare. Vedeți [Comandă de vânzare cu factură de avans](comanda-de-vanzare-cu-factura-de-avans.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu apare imaginea. | Verificați **Include imaginea** și imaginea produsului. |
| Nu apar tranșele. | Verificați că termenul de plată are exact două linii, cu scadențe diferite. |
| Antetele încărcate lipsesc din PDF. | Verificați că sunt selectate în ofertă și că ea nu este confirmată. |

**Proces:** VZ009
