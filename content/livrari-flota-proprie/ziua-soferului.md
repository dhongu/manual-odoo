# Ziua șoferului: livrarea la client

Acest articol este pentru șofer. Descrie cum porniți cursa de pe telefon, cum predați marfa și cum înregistrați un refuz.

## Înainte de a începe

- Aveți cont în portal și ați intrat în cont în browserul telefonului.
- Camionul este încărcat, iar cursa este pregătită de birou.
- Nu folosiți o filă privată a browserului. Acolo, formularul netrimis nu se păstrează.

## 1. Deschideți cursa

Înainte de cursă primiți un e-mail cu data, vehiculul și opririle. Butonul **Deschide cursele mele** din e-mail vă duce în portal. Cursa se deschide pe telefon abia în ziua plecării.

- În portal, apăsați **Cursele mele**.

![Pagina principală a portalului, cu Cursele mele încadrat](images/sofer_10_acasa.png)

- Apăsați pe cursa de azi.

Vedeți cursele de azi și pe cele pornite și neterminate.

## 2. Porniți cursa

- Verificați lista opririlor.
- Apăsați **Pornește cursa**.

![Cursa pregătită pe telefon, cu butonul Pornește cursa încadrat](images/sofer_00_pornire.png)

Dacă biroul a pornit deja cursa, butonul nu mai apare. Treceți la pasul 3.

## 3. Deschideți oprirea

Oprirea cu eticheta **Următoarea** este prima în ordinea planificată.

- Apăsați **Deschide oprirea**.

![Lista opririlor, cu butonul Deschide oprirea încadrat la oprirea următoare](images/sofer_02_cursa.png)

Puteți deschide și altă oprire, dacă situația de pe drum o cere. Mențiunea **Aceeași adresă, alt client** arată că la adresă aveți două opriri, fiecare cu semnătura ei.

:::{important}
Deschideți pagina opririi cât timp aveți semnal. Fără semnal, pagina nu se poate deschide.
:::

## 4. Mergeți la client și descărcați

- Pentru drum, apăsați **Navighează** sau **Waze**. Pentru a anunța clientul, apăsați **Sună**.
- Descărcați marfa din listă.
- Apăsați **Marfa este descărcată**.

![Oprirea, cu butoanele de navigare și butonul Marfa este descărcată încadrate](images/sofer_03_descarcare.png)

Dacă clientul refuză tot înainte de descărcare, treceți la pasul 7.

## 5. Predați marfa

Steluța roșie arată ce este obligatoriu.

- Răspundeți la secțiunea **De colectat**, dacă apare. Vedeți [Colectarea de la client](colectarea-de-la-client.md).
- Faceți cel mult trei poze cu marfa descărcată.
- În **Primită de**, scrieți numele persoanei.
- Cereți semnătura. Pentru a o reface, apăsați **Șterge**.
- Apăsați **Finalizează la …**, butonul cu numele clientului.

![Formularul de predare, cu poza, numele, semnătura și butonul de finalizare încadrate](images/sofer_04_predare.png)

Clientul semnează o singură dată, pentru toate livrările de la oprire. Biroul vede rezultatul imediat.

Dacă browserul cere accesul la poziție și nu îl acordați, oprirea se închide normal, fără poziție.

### Nu este nimeni la primire

- Bifați **Nu este nimeni care să primească marfa**.
- Selectați motivul în **De ce**.
- Faceți poza și finalizați oprirea.

![Formularul cu bifa pentru lipsa primitorului, motivul și poza încadrate](images/sofer_05_nimeni.png)

În **Notă**, scrieți unde ați lăsat marfa.

## 6. Înregistrați un refuz parțial

Folosiți acest pas când clientul primește doar o parte din marfă.

- În formularul de predare, deschideți **Refuză o parte din marfă**.
- Scrieți doar cantitățile refuzate și selectați **Motiv**.
- Completați restul formularului și apăsați **Finalizează la …**.

![Secțiunea Refuză o parte din marfă, cu o cantitate și motivul încadrate](images/sofer_06_refuz_partial.png)

Puneți marfa refuzată înapoi în camion. Odoo pregătește returul, iar depozitul îl verifică la întoarcere.

## 7. Înregistrați un refuz total

Folosiți acest pas când clientul refuză toată marfa de la oprire.

- Apăsați **Refuză toată livrarea**. Butonul apare și înainte, și după descărcare.
- Selectați **Motiv**. Dacă este util, adăugați o notă și poze.
- Apăsați **Salvează refuzul la …**.

![Refuzul întregii livrări, cu motivul, poza și butonul de salvare încadrate](images/sofer_09_refuz_total.png)

Aduceți toată marfa la depozit. Biroul primește o activitate și hotărăște ce urmează.

## 8. Trimiteți din nou, la semnal slab

Mesajul **Netrimis.** arată că formularul este pe telefon, dar nu a ajuns la birou.

- Apăsați **Reîncearcă**.
- Dacă tot nu merge, continuați drumul. Când aveți semnal, deschideți din nou oprirea și trimiteți.

![Formularul netrimis, cu mesajul și butonul Reîncearcă încadrate](images/sofer_07_netrimis.png)

Datele rămân pe acest telefon cel mult 30 de zile. Lista opririlor arată ce nu este trimis. Un formular ajuns deja la birou nu se salvează de două ori.

## Rezultat

Când toate opririle sunt închise, cursa devine **Finalizată**. Duceți la depozit cărucioarele, ambalajele și marfa refuzată.

## Cazuri speciale

| Situație sau mesaj | Ce faceți |
|---|---|
| „Nu aveți nicio cursă azi.” | Sunați la birou. Cursa nu este pregătită sau are alt șofer. |
| Primiți un e-mail că nu mai aveți cursa | Nu mai țineți cont de e-mailul anterior. Dacă primiți din nou cursa, vine alt e-mail. |
| „Cursa nu poate pleca. …” | Anunțați depozitul. O livrare nu este validată sau nimic nu este marcat ca încărcat. |
| O oprire are eticheta **Neîncărcată** | Marfa ei nu este în camion. Treceți la oprirea următoare. |
| „Lipsește semnătura.” | Cereți semnătura. Dacă nu este nimeni, bifați **Nu este nimeni care să primească marfa**. |
| „Clientul refuză toată marfa. Folosiți butonul Refuză toată livrarea.” | Folosiți pasul 7. |
| „… cantitatea refuzată trebuie să fie între 0 și …” | Scrieți cel mult cantitatea afișată lângă produs. |
| „Marfa de la această oprire s-a schimbat. Deschideți din nou oprirea.” | Biroul a modificat livrarea. Deschideți oprirea din nou și verificați marfa. |
| „Serverul nu a preluat formularul…” | Apăsați **Deschide din nou pagina**. Dacă vi se cere, intrați în cont, apoi trimiteți din nou. |
| „Oprirea a fost închisă din altă parte…” | Verificați cu biroul, apoi apăsați **Șterge-l de pe telefon**. |
| „Telefonul nu poate păstra formularul…” | Nu închideți pagina până la trimitere. |
| Ați greșit și oprirea este închisă | Sunați la birou. O persoană cu rolul **Birou distribuție** o poate redeschide, dacă depozitul nu a verificat încă marfa întoarsă. |

**Proces:** DS006
