# Gestionare echipe de vânzări

O echipă de vânzări grupează agenții care lucrează pe aceleași oportunități și oferte. Fiecare echipă are un lider și membri.

## Înainte de a începe

- Aplicația **CRM** este instalată.
- Aveți drepturi de administrator de vânzări.
- Agenții au deja un cont de utilizator în Odoo.

## 1. Deschideți lista echipelor

- Deschideți **CRM → Configurare → Echipe de vânzări**.
- Apăsați **Nou(ă)**.

![Lista echipelor de vânzări, cu butonul Nou(ă)](images/ech_01_lista.png)

## 2. Completați detaliile echipei

- La **Echipa de vânzări**, introduceți numele echipei.
- La **Lider de echipă**, selectați persoana responsabilă.
- Dacă apare câmpul **Depozit implicit**, selectați depozitul echipei.
- Salvați.

![Fișa echipei Vânzări magazin, cu numele, liderul și depozitul implicit](images/ech_02_echipa.png)

Dacă urmăriți o țintă lunară, completați și **Țintă de facturare**. Odoo o folosește în bara de progres din tabloul echipei.

## 3. Adăugați membrii

- În pagina **Membri**, apăsați **Adaugăți Agenți vânzări**.
- Bifați utilizatorii echipei.
- Apăsați **Selectează**, apoi salvați echipa.

![Fereastra Adaugă: Agenți vânzări, cu doi utilizatori bifați și butonul Selectează](images/ech_03_membri.png)

În mod implicit, un agent face parte dintr-o singură echipă. Dacă agentul este deja în altă echipă, Odoo afișează un avertisment și îl mută.

## 4. Permiteți mai multe echipe pentru un agent

Faceți acest pas doar dacă un agent lucrează în mai multe echipe.

- Deschideți **CRM → Configurare → Setări**.
- Bifați **Echipe multiple**.
- Apăsați **Salvează**.

![Setările CRM cu opțiunea Echipe multiple și butonul Salvează](images/ech_04_echipe_multiple.png)

## 5. Setați adresa de e-mail a echipei

Pasul este opțional. Aliasul funcționează doar dacă administratorul a configurat domeniul de e-mail al firmei.

- La **Email Alias**, introduceți numele adresei și selectați domeniul.
- La **Acceptă emailuri de la**, selectați cine poate scrie.

Opțiunile sunt **Toți**, **Parteneri autentificați**, **Numai cei interesați** și **Angajați Autentificați**. Un mesaj trimis la această adresă creează automat o oportunitate sau o pistă pentru echipă.

## 6. Folosiți echipa pe ofertă

Câmpul **Depozit implicit** apare numai dacă funcția de acces pe echipe este instalată la dumneavoastră.

- Pe ofertă, deschideți pagina **Alte informații**.
- La **Echipa de vânzări**, selectați echipa.

Odoo completează câmpul **Depozit** cu depozitul echipei. Verificați depozitul înainte să confirmați oferta.

![Pagina Alte informații a unei oferte, cu echipa selectată și depozitul completat automat](images/ech_05_oferta_depozit.png)

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Echipa nu are depozit implicit. | Odoo păstrează depozitul existent pe ofertă. |
| Comanda vine din import sau dintr-o integrare. | Odoo nu aplică depozitul echipei. Verificați depozitul pe comandă. |
| Un șef de echipă trebuie să vadă doar documentele echipei lui. | Cu aceeași funcție instalată, cereți administratorului grupul **Team Manager**. |

**Proces:** CR001
