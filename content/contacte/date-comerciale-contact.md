# Datele comerciale și de facturare ale contactului

Odoo propune valorile din fișa contactului pe documentele noi pentru acel contact. Completați-le o dată, ca să nu le selectați pe fiecare document.

## Înainte de a începe

- Vedeți câmpurile doar pentru aplicațiile instalate și pentru drepturile dumneavoastră.
- Completați datele de facturare pe firmă, nu pe persoana de contact.

## 1. Vânzări și achiziții

- În fișa contactului, deschideți pagina **Vânzări & Achiziții**.

![Pagina Vânzări & Achiziții, cu grupele Vânzări, Achiziții, Informație fiscală și Diverse](images/con4_vanzari.png)

| Câmp | La ce folosește |
|---|---|
| **Agent de vânzări** | Utilizatorul care se ocupă de client. |
| **Termene plată** | Termenul propus pe documente, separat la vânzări și la achiziții. |
| **Metoda de plată** | Metoda de plată preferată. |
| **Listă de prețuri** | Lista de prețuri aplicată în comenzile de vânzare. |
| **Metodă de livrare** | Metoda de livrare preferată de client. |
| **Grupare RFQ** | Cum adună Odoo cererile de ofertă către furnizor. |
| **Cumpărător** | Utilizatorul care se ocupă de furnizor. |
| **Memento de primire** | E-mailul de confirmare trimis furnizorului înaintea recepției. |
| **Monedă furnizor** | Moneda propusă în comenzile de achiziție. |
| **Poziție fiscală** | O completați doar dacă partenerul are alt regim decât cel implicit. |
| **Referință** | Codul dumneavoastră intern pentru partener. |
| **Industrie** | Domeniul de activitate. |

La **Grupare RFQ** aveți patru opțiuni: **La comandă** (valoarea inițială), **Zilnic**, **Săptămânal** și **Întotdeauna**.

Dacă lucrați cu mai multe companii, apare și câmpul **Companie**. Lăsat gol, contactul este vizibil în toate companiile.

## 2. Contabilitate

- Deschideți pagina **Contabilitate**.
- Completați **Conturi bancare**, dacă plătiți sau încasați prin transfer.

![Pagina Contabilitate, cu conturile bancare, postarea automată și urmărirea facturilor](images/con5_contabilitate.png)

La **Postează automat facturile** stabiliți ce face Odoo cu facturile de la acest furnizor:

- **Întotdeauna**: Odoo postează factura singur;
- **Întreabă după 3 validări fără modificări**: Odoo întreabă după trei facturi confirmate fără corecturi;
- **Niciodată**: confirmați fiecare factură.

Grupa **Urmăriri facturi** arată setările pentru mementouri: **Automat** sau **Manual**, data următoarei reamintiri și responsabilul.

## 3. Note

- În pagina **Note**, scrieți informații interne despre contact.

Dacă avertismentele sunt activate în setări, pagina are și câmpuri de avertisment pentru documente.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Pagina **Contabilitate** a unei persoane de contact are doar un buton spre firmă. | Completați datele pe firmă. |
| Firma are puncte de lucru cu alte conturi. | Adăugați contul pe firmă, nu pe adresă. |

Vedeți și articolul [Creare cont bancar în contact](creare-cont-bancar-in-contact.md).

**Proces:** CT001
