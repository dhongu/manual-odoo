# Creare și partajare sondaj

Acest articol arată cum creați un sondaj, cum îl trimiteți participanților și cum vedeți răspunsurile.

Vedeți și [documentația standard Odoo 19](https://www.odoo.com/documentation/19.0/ro/applications/marketing/surveys/create.html).

## Înainte de a începe

- Aplicația **Sondaje** este instalată.
- Participanții invitați prin e-mail și-au dat acordul să primească mesajul.

## 1. Creați sondajul

- Deschideți **Sondaje → Sondaje** și apăsați **Nou(ă)**.
- Selectați tipul: **Sondaj**, **Sesiune live**, **Evaluare** sau **Personalizat**. **Personalizat** este selectat implicit.
- Scrieți numele sondajului.
- Verificați **Responsabil**. Odoo completează utilizatorul care creează sondajul.

![Sondaj nou cu tipul Sondaj, numele completat și responsabilul](images/son1_sondaj_nou.png)

## 2. Adăugați întrebările

- În pagina **Întrebări**, apăsați **Adăugați o întrebare**.
- Scrieți întrebarea.
- Alegeți tipul. Pentru un singur răspuns: **Alegere multiplă: permis numai un răspuns**.
- La întrebările cu variante, adăugați răspunsurile cu **Adăugă o linie**.
- Apăsați **Salvează & creează nou(ă)** sau **Salvează & Închide**.

![Întrebare cu un singur răspuns, cu cele trei variante](images/son2_intrebare.png)

Dacă răspunsul este obligatoriu, bifați **Răspuns obligatoriu** în pagina **Opțiuni** a ferestrei. Pentru text liber, alegeți **Casetă Text cu Linii Multiple**.

Pentru a grupa întrebările, apăsați **Adaugă o secțiune** și scrieți numele secțiunii.

![Lista de întrebări cu o secțiune, cu butoanele de adăugare](images/son4_intrebari.png)

## 3. Stabiliți opțiunile

- Deschideți pagina **Opțiuni**.
- În **Paginare**, alegeți câte întrebări apar pe o pagină.
- În **Mod Acces**, alegeți **Oricine care are legătura** sau **Numai persoane invitate**.
- Dacă participanții trebuie să aibă cont, bifați **Necesită Autentificare**.

**Permite Roaming** permite întoarcerea la întrebările anterioare. **Aleatorizat pe secțiune** afișează întrebări alese la întâmplare.

![Pagina Opțiuni, cu paginarea, modul de acces și autentificarea](images/son5_optiuni.png)

## 4. Scrieți mesajele

- În pagina **Descriere**, explicați pe scurt scopul sondajului. Textul apare înaintea primei întrebări.
- În pagina **Finalizare Mesaj**, scrieți mulțumirea de la sfârșit.

![Pagina Descriere, cu textul de prezentare](images/son6_mesaje.png)

## 5. Testați și partajați

- Apăsați **Test** și completați sondajul, pentru a verifica întrebările.
- Apăsați **Partajează**.
- Copiați **Link sondaj** și trimiteți-l participanților.

![Fereastra de partajare, cu linkul sondajului](images/son7_partajare.png)

Pentru invitații prin e-mail:

- Activați **Trimiteți prin email**.
- Completați **Destinatari** sau **E-mailuri suplimentare**.
- Verificați subiectul și textul, apoi apăsați **Trimite**.

:::{important}
**Trimite** expediază invitațiile la toate adresele. Citiți întâi textul: șablonul implicit vorbește despre o certificare și conține o dată de exemplu.
:::

![Câmpurile pentru destinatarii invitației prin e-mail](images/son8_email.png)

## 6. Participantul completează sondajul

Participantul deschide linkul și apasă **Start sondaj**.

![Pagina de început a sondajului](images/son9_start.png)

El alege răspunsul și apasă **Continuați**. La ultima pagină apasă **Trimite** și confirmă.

![Prima întrebare din sondaj, cu un răspuns ales și butonul Continuați](images/son10_raspuns.png)

## 7. Vedeți rezultatele

- Pe sondaj, apăsați **Vezi rezultate**. Butonul apare după primul răspuns.

![Sondajul cu un participant și butonul Vezi rezultate](images/son11_vezi_rezultate.png)

Odoo afișează un grafic pentru întrebările cu variante și o listă pentru textele libere.

![Pagina de rezultate, cu graficul primei întrebări și răspunsul liber](images/son12_rezultate.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Test** nu apare. | Adăugați cel puțin o întrebare. |
| Nu mai vreți să primiți răspunsuri. | Apăsați **Închide**. Sondajul este arhivat. |
| Vreți să redeschideți un sondaj închis. | Apăsați **Redeschidere**. |
| În **Partajează** nu vedeți **Link sondaj**. | Aveți **Numai persoane invitate**. Trimiteți invitații prin e-mail sau schimbați **Mod Acces**. |

**Proces:** SDJ001
