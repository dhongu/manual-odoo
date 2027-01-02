# Creare oportunitate și trimitere oferte

O oportunitate este o vânzare posibilă pe care o urmăriți pe etape. Din oportunitate creați oferta, o trimiteți clientului și apoi închideți oportunitatea.

## Înainte de a începe

- Aplicațiile **CRM** și **Vânzări** sunt instalate. Fără **Vânzări**, nu puteți crea oferte din CRM.
- Produsele pe care le ofertați există în Odoo.

## 1. Creați oportunitatea

- Deschideți **CRM → Vânzări → Oportunitățile mele**.
- Apăsați **Nou(ă)**.
- La **Contact**, selectați compania sau persoana. Puteți crea contactul pe loc.
- Completați **Numele oportunității** și venitul estimat.
- Verificați **Email Contact** și, dacă aveți, **Telefon Contact**.
- Apăsați **Adaugă**.

![Fluxul de oportunități, cu formularul rapid completat și butonul Adaugă](images/opo_01_creare.png)

## 2. Creați oferta

- Deschideți oportunitatea.
- Apăsați **Ofertă nouă**.

![Formularul oportunității, cu butonul Ofertă nouă](images/opo_02_oportunitate.png)

Odoo deschide o ofertă cu clientul deja completat.

## 3. Completați și trimiteți oferta

- În **Linii comandă**, apăsați **Adaugă linie** pentru fiecare produs. Completați cantitatea și verificați prețul.
- La **Expirare**, verificați până când este valabilă oferta.
- Apăsați **Trimite**.

![Oferta cu două linii, data de expirare și butonul Trimite](images/opo_03_oferta.png)

Odoo deschide un mesaj cu oferta atașată în format PDF. Verificați destinatarul și textul. Apoi apăsați **Trimite** în fereastră.

:::{warning}
Butonul **Trimite** din fereastră trimite e-mailul clientului. Un e-mail trimis nu mai poate fi retras.
:::

Pentru detalii despre ofertă, vedeți [Formular de ofertă](../vanzari/formular-de-oferta.md) și [Formular de ofertă - tipărire și trimitere](../vanzari/formular-de-oferta-tiparire.md).

## 4. Confirmați oferta

După acceptul clientului, apăsați **Confirmă**. Oferta devine comandă de vânzare.

![Antetul ofertei, cu butonul Confirmă](images/opo_04_confirmare.png)

Pentru livrare și facturare, vedeți [Comandă de vânzare - livrare integrală](../vanzari/comanda-de-vanzare-livrare-integrala.md).

## 5. Închideți oportunitatea

Confirmarea comenzii nu marchează singură oportunitatea ca fiind câștigată.

- Reveniți pe oportunitate.
- Apăsați **Câștigat(ă)**.

![Oportunitatea cu butonul inteligent Comenzi și butonul Câștigat(ă)](images/opo_05_castigata.png)

Odoo afișează banda verde **Câștigat(ă)**, mută oportunitatea în etapa **Câștigat(ă)** și pune probabilitatea la 100%.

![Oportunitatea câștigată, cu banda verde și etapa finală](images/opo_06_rezultat.png)

Dacă vânzarea se pierde, apăsați **Pierdut(ă)**. Vedeți [Gestionare oportunități pierdute](gestionare-oportunitati-pierdute.md).

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu vedeți butonul **Ofertă nouă**. | Verificați că aplicația **Vânzări** este instalată și că aveți drept de acces la vânzări. |
| Comanda are o valoare mai mare decât venitul estimat. | La confirmare, Odoo actualizează venitul estimat al oportunității. |

**Proces:** CR004
