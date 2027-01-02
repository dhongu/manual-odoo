# Creare și partajare sondaj

Acest articol arată cum creați un sondaj, cum îl trimiteți participanților și cum vedeți răspunsurile.

Vedeți și [documentația standard Odoo 20](https://www.odoo.com/documentation/20.0/ro/applications/marketing/surveys/create.html).

## Înainte de a începe

- Aplicația **Sondaje** este instalată.
- Participanții invitați prin e-mail și-au dat acordul să primească mesajul.

## 1. Creați sondajul

- Deschideți **Sondaje → Sondaje** și apăsați **Nou(ă)**.
- Selectați tipul: **Sondaj**, **Sesiune live**, **Evaluare** sau **Personalizat**. **Personalizat** este selectat implicit.
- Scrieți numele sondajului.
- Verificați **Responsabil**. Odoo completează utilizatorul care creează sondajul.

![Sondaj nou cu tipul Sondaj, numele completat și responsabilul](images/son_02_sondaj_nou.png)

## 2. Adăugați întrebările

- În pagina **Întrebări**, apăsați **Adăugați o întrebare**.
- Alegeți tipul, de exemplu **Selecție unică** sau **Text lung**.
- Scrieți întrebarea.
- La întrebările cu variante, adăugați răspunsurile în **Alegeri**.
- Dacă răspunsul este obligatoriu, în pagina **Opțiuni** a ferestrei bifați **Răspuns obligatoriu**.
- Apăsați **Salvează & creează nou(ă)** sau **Salvează & Închide**.

![Întrebare cu selecție unică, cu cele trei variante de răspuns](images/son_03_intrebare.png)

Pentru a grupa întrebările, apăsați **Adaugă o secțiune** și scrieți numele secțiunii.

![Lista de întrebări cu o secțiune, cu butoanele de adăugare](images/son_04_intrebari.png)

## 3. Stabiliți opțiunile

- Deschideți pagina **Opțiuni**.
- În **Paginare**, alegeți câte întrebări apar pe o pagină.
- În **Mod Acces**, alegeți **Oricine care are legătura** sau **Numai persoane invitate**.
- Dacă participanții trebuie să aibă cont, bifați **Necesită Autentificare**.

**Navigare liberă** permite întoarcerea la întrebările anterioare. **Aleatorizat pe secțiune** afișează întrebări alese la întâmplare.

![Pagina Opțiuni, cu paginarea, modul de acces și autentificarea](images/son_05_optiuni.png)

## 4. Scrieți mesajele

- Deschideți pagina **Mesaje**.
- În **Mesaj introductiv**, explicați pe scurt scopul sondajului.
- În **Finalizare mesaj**, scrieți mulțumirea de la sfârșit.

![Pagina Mesaje, cu mesajul introductiv și cel de final](images/son_06_mesaje.png)

## 5. Testați și partajați

- Apăsați **Test** și completați sondajul, pentru a verifica întrebările.
- Apăsați **Partajează**.
- Copiați **Link sondaj** și trimiteți-l participanților.

![Fereastra de partajare, cu linkul sondajului și comutatorul de e-mail](images/son_07_partajare_link.png)

Pentru invitații prin e-mail:

- Activați **Trimiteți prin email**.
- Completați **Către** sau **E-mailuri suplimentare**.
- Verificați subiectul și textul, apoi apăsați **Trimite**.

:::{warning}
**Trimite** expediază invitațiile la toate adresele. În editor apar toate variantele textului, iar e-mailul păstrează doar varianta potrivită.
:::

![Câmpurile pentru destinatarii invitației prin e-mail](images/son_08_trimitere_email.png)

## 6. Participantul completează sondajul

Participantul deschide linkul, apasă **Start sondaj** și răspunde. Apoi apasă **Continuați** după fiecare pagină.

![Prima întrebare din sondaj, cu un răspuns ales și butonul Continuați](images/son_09_completare.png)

## 7. Vedeți rezultatele

- Pe sondaj, apăsați **Vezi rezultate**. Butonul apare după primul răspuns.

Odoo afișează un grafic pentru întrebările cu variante și o listă pentru textele libere.

![Pagina de rezultate, cu graficul primei întrebări și răspunsul liber](images/son_10_rezultate.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Butonul **Test** nu apare. | Adăugați cel puțin o întrebare. |
| Nu mai primiți răspunsuri. | Apăsați **Închide**. Sondajul este arhivat. |
| Vreți să redeschideți un sondaj închis. | Apăsați **Redeschidere**. |
| În **Partajează** nu vedeți **Link sondaj**. | Aveți **Numai persoane invitate**. Trimiteți invitații prin e-mail sau schimbați **Mod Acces**. |

**Proces:** SDJ001
