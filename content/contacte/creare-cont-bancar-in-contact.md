# Creare cont bancar în contact

Adăugați contul bancar al unui client sau furnizor direct în fișa lui.

## Înainte de a începe

- Aveți nevoie de drept în facturare sau contabilitate, altfel pagina **Facturare** nu apare.
- Contul se adaugă pe firmă, nu pe persoana de contact.

## 1. Adăugați contul

- Deschideți contactul și apoi pagina **Facturare**.
- În câmpul **Conturi bancare**, scrieți IBAN-ul.
- Selectați **Creează și editează...**.

![Câmpul Conturi bancare cu IBAN-ul scris și opțiunile de creare](images/con_cont_bancar_camp.png)

## 2. Completați datele

- Verificați **Numar de Cont**. Odoo marchează contul ca **IBAN** dacă formatul este valid. Marcajul nu arată că acel cont aparține furnizorului.
- Verificați **Nume titular**. Odoo propune numele contactului.
- Dacă este nevoie, completați **BIC/SWIFT**.
- În pagina **Informații bancare**, completați numele și adresa băncii.
- Apăsați **Salvează**.

![Fereastra contului bancar, cu IBAN-ul recunoscut și numele titularului](images/con_cont_bancar_formular.png)

## 3. Verificați contul înainte de plată

Un cont nou apare cu roșu în fișă, deoarece nu este marcat de încredere.

![Cont bancar neverificat, afișat cu roșu în pagina Facturare](images/con_cont_bancar_pe_contact.png)

:::{warning}
Fraudele cu facturi folosesc conturi bancare false. Confirmați IBAN-ul cu furnizorul, de exemplu telefonic, la un număr pe care îl aveți deja.
:::

- După verificare, activați **Cont bancar de încredere**.

Opțiunea are nevoie de dreptul **Validează contul bancar** sau de administrator. Cât timp contul este de încredere, numărul lui și partenerul nu se pot modifica.
