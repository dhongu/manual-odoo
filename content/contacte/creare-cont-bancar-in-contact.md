# Creare cont bancar în contact

Adăugați contul bancar al unui client sau furnizor direct în fișa lui.

## Înainte de a începe

- Aveți nevoie de drept în facturare sau în contabilitate, altfel pagina **Contabilitate** nu apare.
- Adăugați contul pe firmă, nu pe persoana de contact.

## 1. Adăugați contul

- Deschideți contactul și apoi pagina **Contabilitate**.
- În câmpul **Conturi bancare**, scrieți IBAN-ul.
- Selectați **Creează și editează...**.

![Câmpul Conturi bancare cu IBAN-ul scris și opțiunile de creare](images/con20_cont_camp.png)

## 2. Completați datele

- Verificați **Număr de cont**. Semnul verde arată un IBAN cu format valid. Nu arată că acel cont aparține furnizorului.
- Verificați **Numele deținătorului contului**. Odoo propune numele contactului.
- Dacă este nevoie, selectați **Bancă** și **Moneda**.
- Apăsați **Salvează**.

![Fereastra contului bancar, cu IBAN-ul, numele deținătorului și banca](images/con21_cont_formular.png)

## 3. Verificați contul înainte de plată

Un cont nou apare cu roșu în fișă, deoarece nu este marcat de încredere.

![Cont bancar neverificat, afișat cu roșu în pagina Contabilitate](images/con22_cont_pe_contact.png)

:::{warning}
Fraudele cu facturi folosesc conturi bancare false. Confirmați IBAN-ul cu furnizorul, de exemplu telefonic, la un număr pe care îl aveți deja.
:::

- După verificare, apăsați pe contul din fișă.
- Activați comutatorul **Plată**. Starea se schimbă din **Nesigur**.
- Apăsați **Salvează**.

![Fereastra contului bancar, cu comutatorul Plată în starea Nesigur](images/con23_cont_incredere.png)

Comutatorul cere dreptul **Validează contul bancar** sau drept de administrator. Cât timp contul este de încredere, numărul și partenerul lui nu se pot modifica.

