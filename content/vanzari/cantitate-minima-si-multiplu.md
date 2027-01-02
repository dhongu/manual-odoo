# Cantitate minimă și multiplu de vânzare

Unele produse se vând doar în ambalaje întregi sau doar de la o anumită cantitate. Acest articol arată cum stabiliți aceste reguli pe produs. Odoo corectează apoi singur cantitatea de pe liniile ofertelor și comenzilor de vânzare.

Responsabilul de produse stabilește regulile, iar vânzătorul introduce comenzile.

## Înainte de a începe

- Funcția de cantitate minimă și multiplu este instalată în baza dumneavoastră.
- Aveți dreptul de a modifica produsele.
- Pentru produsele cu variante, aveți variantele de produs activate.

Regula se poate aplica și în magazinul online, iar acolo bifa **Verifică cantitatea pe website** o poate limita la comenzile de pe site.

## 1. Stabiliți regulile pe produs

- Deschideți **Vânzări → Produse → Produse** și apoi produsul.
- Deschideți pagina **Vânzări**.
- În grupul **Cantitate**, completați **Cantitate multiplă**. Cantitatea de pe comandă se rotunjește în sus la un multiplu al acestei valori.
- Completați **Cantitate minimă**, adică cea mai mică cantitate pe care o vindeți.
- Salvați.

Valoarea 0 sau 1 la **Cantitate multiplă** înseamnă fără multiplu. Valoarea 0 la **Cantitate minimă** înseamnă fără minim. Un produs nou are multiplul 1 și minimul 0, deci nu are restricții.

Exprimați ambele valori în unitatea de măsură a produsului.

![Fișa produsului Cutie șuruburi M8, pagina Vânzări: Cantitate multiplă 5,00 și Cantitate minimă 10,00](images/cmm_01_produs_cantitati.png)

### Produse cu mai multe variante

Dacă produsul are mai multe variante, grupul **Cantitate** nu apare pe fișa produsului. Stabiliți regulile pe fiecare variantă:

- Apăsați butonul **Variante** din fișa produsului.
- Deschideți varianta și completați grupul **Cantitate**.

![Varianta unui produs, pagina Vânzări: Cantitate multiplă 6,00 și Cantitate minimă 12,00](images/cmm_03_varianta_cantitati.png)

:::{important}
Valorile date la crearea unui produs cu mai multe variante nu ajung pe variante. Completați-le apoi pe fiecare variantă.
:::

## 2. Introduceți oferta

- Deschideți **Vânzări → Comenzi → Oferte** și apăsați **Nou(ă)**.
- Selectați clientul în câmpul **Client**.
- Adăugați produsul și completați coloana **Cantitate**.

Odoo corectează cantitatea când selectați produsul sau când modificați cantitatea:

1. Dacă cantitatea este sub minim, Odoo o ridică la minim.
2. Apoi Odoo rotunjește rezultatul în sus, la primul multiplu.

Exemple pentru minimul 10 și multiplul 5:

| Cantitate introdusă | Cantitate pe linie |
|---|---|
| 7 | 10 |
| 12 | 15 |
| 20 | 20 |

Dacă minimul nu este multiplu, contează amândouă regulile. Cu minimul 12 și multiplul 5, cantitatea 7 devine 15.

Odoo nu afișează niciun mesaj la corectare. Verificați cantitatea de pe linie înainte de a trimite oferta.

![Oferta cu două linii Cutie șuruburi M8: cantitatea 7 a devenit 10,00, iar cantitatea 12 a devenit 15,00](images/cmm_02_comanda_cantitati_corectate.png)

Odoo aplică regulile și la modificarea ulterioară a liniei, chiar după confirmare. Le aplică și liniilor create prin import.

După confirmare, livrați și facturați cantitatea corectată. Pașii sunt în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## Cazuri speciale

| Situație | Ce se întâmplă |
|---|---|
| Cantitatea este 0 sau negativă | Odoo nu o modifică. |
| Linia are altă unitate de măsură decât produsul | Odoo convertește minimul și multiplul în unitatea liniei, apoi le aplică. |
| Modificați doar unitatea de măsură a liniei | Cantitatea introdusă nu se convertește. Odoo o modifică doar dacă nu respectă regulile în noua unitate. |
| Mesajul „Multiplicatorul cantității de vânzare trebuie să fie mai mare sau egal cu zero.” | Ați introdus un multiplu negativ. Introduceți 0 sau o valoare pozitivă. |
| Mesajul „Cantitatea minimă de vânzare trebuie să fie mai mare sau egală cu zero.” | Ați introdus un minim negativ. Introduceți 0 sau o valoare pozitivă. |

Exemplu pentru unități de măsură, la un produs cu minimul 12 și multiplul 6 unități:

- 12 unități modificate în pachete de 6 devin 12 pachete, deoarece minimul este acum 2 pachete;
- 3 pachete modificate în unități devin 12 unități, deoarece 3 este sub minim.

:::{important}
După ce modificați unitatea de măsură, verificați cantitatea. Aceeași cifră înseamnă altă cantitate de marfă.
:::
