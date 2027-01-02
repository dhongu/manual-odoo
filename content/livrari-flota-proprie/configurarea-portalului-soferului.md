# Portalul șoferului: acces și dovada livrării

Șoferul lucrează pe telefon, în portalul Odoo. Acest articol descrie cum îi dați acces și ce stabiliți că trebuie să înregistreze la fiecare client.

## Înainte de a începe

- Cursele și vehiculele sunt configurate. Vedeți [Configurarea curselor](configurarea-curselor.md).
- Șoferul există în aplicația **Contacte** și are o adresă de e-mail proprie.
- Aveți drepturi de administrator în aplicația **Inventar**. Pentru setări și pentru accesul la portal aveți nevoie și de drepturi de administrator Odoo.

## 1. Dați șoferului acces la portal

- Deschideți contactul șoferului în aplicația **Contacte**.
- Selectați **Acțiuni → Permite acces portal**.
- În fereastra deschisă, verificați adresa de e-mail și apăsați **Primește acces**.

Odoo trimite șoferului un e-mail cu invitația. Șoferul își alege singur parola.

## 2. Legați șoferul de vehicul

- În aplicația **Flotă**, deschideți vehiculul.
- În câmpul **Șofer**, selectați contactul care are acces la portal.

Odoo completează șoferul pe cursă când selectați vehiculul. Șoferul vede doar cursele în care este el în câmpul **Șofer**.

:::{important}
Dacă pe cursă este alt contact cu același nume, șoferul nu vede cursa.
:::

## 3. Stabiliți dovada livrării

- Deschideți **Inventar → Configurare → Setări**, secțiunea **Operații**.
- La **Dovada livrării**, bifați ce este obligatoriu în fiecare caz.

![Setarea Dovada livrării, cu bifele Poză, Semnătură și Nume pentru cele trei cazuri](images/sofer_01_setari.png)

Valorile de pornire sunt:

| Caz | Poză | Semnătură | Nume |
|---|---|---|---|
| **Livrare obișnuită** | obligatorie | obligatorie | obligatoriu |
| **Descărcare noaptea** | obligatorie | opțională | opțional |
| **Nimeni la primire** | obligatorie | opțională | opțional |

Cazul **Descărcare noaptea** se aplică adreselor care au această bifă. Cazul **Nimeni la primire** se aplică atunci când șoferul bifează că nu este nimeni care să primească marfa.

## 4. Alegeți cine urmărește refuzurile

- La **Refuzuri urmărite de**, selectați persoana care primește o activitate pentru fiecare livrare refuzată integral.
- Apăsați **Salvează**.

Dacă lăsați câmpul gol, activitatea ajunge la responsabilul lotului sau al livrării. Dacă nici ei nu sunt completați, o primește cel care a creat cursa.

:::{tip}
Completați câmpul. La cursele deschise automat nu există un utilizator care a creat cursa, deci activitatea se poate pierde. Alegeți o persoană cu rolul **Birou distribuție**, ca să poată corecta și rezultatul unei opriri.
:::

## 5. Stabiliți e-mailul către șofer

Când planificatorul marchează cursa pregătită, Odoo trimite șoferului un e-mail cu data, vehiculul și opririle.

- Pe contactul șoferului, verificați adresa de e-mail și limba. E-mailul pleacă în limba contactului.
- Dacă vreți să trimiteți cursele doar manual, scoateți bifa **E-mail către șofer** din aceleași setări și salvați.

Setarea este activă de la început, pentru fiecare companie.

## 6. Verificați listele de motive

Șoferul alege motivul dintr-o listă, fără să scrie text.

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Motive pentru lipsa primitorului**.
- Adăugați, redenumiți sau reordonați motivele.

![Lista motivelor pentru lipsa primitorului, cu butonul Nou(ă) încadrat](images/sofer_11_motive_lipsa.png)

- Deschideți **Inventar → Configurare → Gestiunea depozitului → Motive de refuz** și procedați la fel.

Odoo vine cu motivele uzuale: **Lăsată în locul convenit**, **Locația este închisă** și **Clientul nu răspunde**, respectiv **Deteriorat la transport**, **Dimensiune greșită**, **Client absent** și **Șantier nepregătit**.

## 7. Pregătiți telefonul șoferului

- Cereți șoferului să intre în portal din browserul telefonului și să păstreze pagina la favorite.
- Cereți-i să nu folosească o filă privată. Într-o filă privată, formularul netrimis nu se păstrează.
- La prima livrare, browserul poate cere accesul la cameră și la poziție. Poziția este opțională.

:::{important}
Pozele, semnătura, numele și poziția sunt date personale. Informați șoferii și clienții și stabiliți cât timp le păstrați. Semnătura de pe telefon este o dovadă internă, nu o semnătură electronică calificată.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Șoferul vede „Nu aveți nicio cursă azi.” | Verificați data, starea **Pregătită** și câmpul **Șofer** de pe cursă. |
| Șoferul nu a primit invitația | Deschideți din nou **Permite acces portal** și apăsați **Invită din nou**. |
| Șoferul nu a primit e-mailul cursei | Verificați adresa de pe contact, apoi apăsați **Trimite șoferului** pe cursă. |
| Un șofer pleacă din firmă | Deschideți **Permite acces portal** și apăsați **Revocă accesul**. |

Pentru lucrul zilnic al șoferului, vedeți [Ziua șoferului](ziua-soferului.md).

**Proces:** DS002
