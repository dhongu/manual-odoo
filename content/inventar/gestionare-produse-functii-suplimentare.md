# Gestionare produse: funcții suplimentare

Acest articol completează articolul [Gestionare produse](gestionare-produse.md). Fiecare secțiune apare doar dacă firma folosește funcția respectivă.

## 1. Codificarea automată

Administratorul configurează codurile pe categorie.

- Deschideți **Inventar → Configurare → Produse → Categorii** și deschideți categoria.
- În grupul **Produse**, selectați **Secvență cod**.
- Pentru cod de bare, bifați **Generează cod de bare** și selectați **Sursă cod de bare**.
- Salvați.

![Categoria cu secvență de coduri și cod de bare cu prefix intern](images/prod_08_categorie_cod.png)

Sursa poate fi **Prefix intern** (2 cifre între 20 și 29) sau prefixul de companie GS1 primit de la GS1.

Odoo generează referința la salvarea produsului. Dacă ați scris referința manual, Odoo o păstrează și nu mai generează codul de bare.

Pentru un produs existent, deschideți meniul de acțiuni (rotița) și apăsați **Forțează un nou cod intern**. Codul de bare existent nu se schimbă.

Cu **Găsește duplicat**, din același meniu, listați produsele cu aceeași referință.

![Meniul de acțiuni al produsului, cu Găsește duplicat și Forțează un nou cod intern](images/prod_09_actiuni.png)

Codurile pentru variante, formate din rădăcină și valori de atribute, sunt descrise în articolul [Variante și atribute: reguli și căutare](variante-si-atribute-reguli-si-cautare.md).

## 2. Producătorul, dimensiunile și valabilitatea

Producătorul nu este același lucru cu furnizorul: marfa cumpărată de la un angrosist are tot producătorul ei.

- Pe fișa partenerului, în **Vânzări & Achiziții**, bifați **Este producător**.
- Pe produs, în **Informații generale**, selectați **Producător**. Lista conține doar partenerii marcați.
- Completați **Dimensiuni** (text liber) și **Valabilitate**, cu unitatea ei, de exemplu 21 de zile.

Vânzările pe producător se citesc în **Analize facturi**, cu gruparea **Producător**. Raportul folosește producătorul actual al produsului, și pentru facturile vechi.

**Valabilitate** este informativă. Ea nu calculează data de expirare a loturilor.

## 3. Liste de produse

O listă de produse este o regulă de selecție, nu o colecție fixă. Alte funcții, de exemplu feed-urile pentru platforme, folosesc lista.

- Deschideți **Vânzări → Produse → Listă produse** și apăsați **Nou(ă)**.
- Completați numele. În **Produse**, definiți filtrul.
- În **Limită**, introduceți numărul maxim de produse folosite (implicit 80).
- Salvați.

![Listă de produse cu filtrul pe categorie și limita 80](images/prod_10_lista_produse.png)

Un produs nou care respectă filtrul intră singur în listă.

## 4. Categorii pe companie

Dacă aveți mai multe firme în aceeași bază, categoriile sunt comune în mod implicit. Administratorul le poate separa.

- Activați modul dezvoltator.
- Deschideți **Setări → Configurări generale**, blocul **Companii**.
- Debifați **Trimite categoria de produse tuturor companiilor** și apăsați **Salvează**.
- Pe fiecare categorie, completați **Companie**. Lăsați câmpul gol pentru o categorie comună.

:::{important}
La instalarea funcției, categoriile existente primesc compania utilizatorului care o instalează. Verificați-le înainte de a debifa opțiunea.
:::

Un produs nou primește compania curentă. Pentru un produs comun, goliți câmpul **Companie**.

## 5. Protecția istoricului de pe produs

Cu această funcție, mesajele și notele de pe produs nu pot fi editate sau șterse de oricine. Le pot modifica doar utilizatorii cu dreptul **Șterge mesajele din Chatter ale produsului**.

- Deschideți fișa utilizatorului, pagina **Drepturi de acces**.
- La **Produse**, în categoria **Date de bază**, selectați **Șterge mesajele din Chatter ale produsului**.

:::{important}
Rubrica **Produse** acceptă o singură opțiune. Dacă utilizatorul avea **Creează**, adăugați-l în grup din **Setări → Utilizatori & Companii → Grupuri** (modul dezvoltator).
:::

Fără acest drept, Odoo refuză ștergerea cu un mesaj despre permisiune. Ștergerea unui atașament direct din conversație nu este protejată.
