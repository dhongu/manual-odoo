# Confirmarea comenzilor peste limita de credit

Vânzătorul confirmă oferta. Dacă Odoo blochează comanda, aprobatorul decide dacă o permite.

## Înainte de a începe

- Administratorul a configurat verificarea, după [Setările verificării](02-setarile-verificarii.md).
- Clientul are o limită de credit sau facturi care intră în verificare.

## 1. Creați oferta

- În **Vânzări**, apăsați **Nou(ă)** și selectați clientul.
- Verificați **Termene plată**, deoarece influențează verificarea.
- Adăugați produsele și salvați.

## 2. Urmăriți avertismentele

Pe ofertă pot apărea avertismente orientative, de exemplu că firma a atins limita de credit. Semnul sigur al blocării este butonul **Cere confirmare**.

![Oferta cu avertismentul de limită, butoanele Confirmă și Cere confirmare](../images/cr03_01_oferta.png)

Avertismentele folosesc datele firmei, și pentru comenzile făcute pe o persoană de contact.

## 3. Confirmați comanda

- Apăsați **Confirmă**.

Dacă verificarea trece, oferta devine **Comandă de vânzare**. Dacă nu trece, Odoo afișează fereastra **Operație invalidă** și nu începe livrarea.

![Fereastra Operație invalidă, cu datoria, comanda curentă și limita](../images/cr03_02_blocat.png)

Mesajul este: **„Limita credit atinsă. De încasat: … Comanda curentă: … Limita credit: …”**.

**Exemplu:** limita este 500 lei, datoria este 320 lei, iar toleranța este 1.

- O comandă de 181 lei se confirmă, deoarece depășirea este de 1 leu.
- O comandă de 181,50 lei este blocată.

Dacă clientul are facturi restante, comanda este blocată și sub limită: **„Există facturi restante: …”**. Restanța se calculează pe fiecare scadență.

Dacă firma este blocată la credit, mesajul spune motivul blocării.

Pentru aprobare, continuați cu [Aprobarea comenzilor peste limită](04-aprobarea-comenzilor-peste-limita.md).
