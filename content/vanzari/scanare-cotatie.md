# Adăugarea produselor pe cotație prin scanare

Cu un cititor de coduri de bare, adăugați produsele pe ofertă fără să le căutați în listă. Fiecare scanare adaugă produsul sau crește cantitatea lui cu 1. În interfață, cotația se numește **Ofertă**.

Articolul este pentru agentul de vânzări și pentru operatorul de la tejghea sau din magazin.

Scanarea nu generează note contabile. Prețul și taxele se completează ca la adăugarea manuală a produsului.

## Înainte de a începe

- Aveți nevoie de dreptul de utilizator în **Vânzări**, ca să creați și să modificați oferte.
- Conectați cititorul la calculator în modul tastatură. Tasta **Enter** după cod nu este obligatorie.
- Testați cititorul într-un câmp de text: codul citit apare acolo.
- Fiecare produs scanat are nevoie de un **Cod de bare** completat.

Nu există o setare de activat. Scanarea funcționează în formularul oricărei oferte.

Dacă scanarea nu face nimic în baza dumneavoastră, funcția nu este activată. Această funcție există doar cu modulul Terrabit pentru scanarea produselor pe ofertă.

## 1. Verificați codul de bare pe produs

- Deschideți **Vânzări → Produse → Produse** și deschideți produsul.
- În pagina **Informații generale**, verificați câmpul **Cod de bare**.

La produsele cu variante, completați codul pe fiecare variantă. Odoo caută codul variantei scanate.

![Fișa produsului Filtru ulei tractor, cu câmpul Cod de bare completat](images/scq_01_produs_cod_bare.png)

## 2. Deschideți o ofertă

- Deschideți **Vânzări → Comenzi → Oferte** și apăsați **Nou(ă)**.
- Completați **Client**.

Lăsați formularul deschis și cursorul în afara câmpurilor. Dacă ați scris într-un câmp, apăsați pe o zonă goală a formularului înainte de scanare.

![Ofertă nouă, fără linii, pregătită pentru scanare](images/scq_02_cotatie_goala.png)

## 3. Scanați primul produs

- Scanați codul de pe etichetă.

Odoo adaugă o linie cu cantitatea 1, în unitatea de măsură a produsului. În colțul ecranului apare mesajul „Info. Produsul ... a fost adăugat”.

- Verificați produsul, cantitatea și prețul de pe linie.

![Oferta cu linia adăugată prin scanare și mesajul de confirmare](images/scq_03_prima_scanare.png)

## 4. Scanați din nou același produs

- Scanați încă o dată același cod.

Odoo nu creează o linie nouă. El crește cantitatea liniei cu 1 și afișează mesajul „Cantitatea produsului ... a fost setată la 2.0”.

Dacă produsul este pe mai multe linii în aceeași unitate, Odoo crește doar prima linie.

![Linia produsului cu cantitatea 2 după a doua scanare](images/scq_04_a_doua_scanare.png)

### Produsul este deja pe ofertă în altă unitate

Dacă linia existentă este în altă unitate, de exemplu duzină, Odoo nu o modifică. El adaugă o linie nouă, cu 1 în unitatea de bază a produsului.

![Aceeași ofertă cu o linie în duzini și o linie nouă în unități](images/scq_05_alta_unitate.png)

## 5. Salvați oferta

- După ultima scanare, apăsați pictograma de salvare de lângă numărul ofertei.

Scanarea modifică formularul, dar salvarea rămâne pasul dumneavoastră. Apoi trimiteți sau confirmați oferta ca de obicei, ca în articolul [Comandă de vânzare - livrare integrală](comanda-de-vanzare-livrare-integrala.md).

## 6. Rezolvați mesajele de eroare

La aceste mesaje, Odoo nu modifică liniile.

**Cod necunoscut:** „Nu există un produs cu codul de bare ...”. Verificați codul de pe produs și verificați dacă produsul este arhivat.

![Mesaj de eroare pentru un cod care nu există pe niciun produs](images/scq_06_cod_necunoscut.png)

**Produs care nu se vinde:** „Produsul ... nu poate fi vândut”. Pe produs, bifa **Vânzări** de sub nume este debifată.

![Mesaj de eroare pentru un produs care nu se vinde](images/scq_07_produs_nevandabil.png)

**Cod de ambalaj:** „Codul de bare ... aparține unui ambalaj al produsului ...”. Adăugați produsul manual și selectați unitatea de măsură a ambalajului.

![Mesaj de eroare pentru codul de bare al unui ambalaj](images/scq_08_cod_ambalaj.png)

Mesajele de informare și cele de eroare pot arăta la fel. Citiți primul cuvânt din mesaj: **Info** sau **Eroare**.

## Comenzile confirmate sau anulate

Scanarea funcționează doar în stările **Ofertă** și **Ofertă trimisă**. Pe o comandă confirmată sau anulată, Odoo afișează „Starea comenzii nu permite scanarea”.

![Comandă de vânzare confirmată, cu mesajul care refuză scanarea](images/scq_09_comanda_confirmata.png)

La o comandă confirmată, adăugați produsul manual pe o linie nouă.

:::{important}
Anularea unei comenzi afectează livrările și facturile ei. Nu anulați o comandă doar ca să puteți scana.
:::

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| La scanare nu se întâmplă nimic. | Apăsați în afara câmpurilor și scanați din nou. Verificați cititorul într-un câmp de text. |
| Codul apare scris într-un câmp. | Ștergeți textul din câmp. Apăsați pe o zonă goală și scanați din nou. |
| Codul are mai puțin de 3 caractere. | Odoo nu îl preia. Folosiți un cod mai lung. |
| Codul este al altei companii. | Odoo caută doar produsele companiei din ofertă și produsele comune. |
| Ați scanat un produs în plus. | Corectați cantitatea sau ștergeți linia cu pictograma de coș. |
