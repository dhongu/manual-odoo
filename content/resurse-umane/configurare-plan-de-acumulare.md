# Configurare plan de acumulare

Cu un plan de acumulare, angajatul primește zilele libere treptat, de exemplu în fiecare lună.

## Înainte de a începe

- Aveți nevoie de dreptul de **Administrator** în aplicația **Concediu**.
- Planul se leagă de un tip de concediu care necesită alocare.
- Stabiliți ritmul și plafoanele după contractele și regulamentul firmei.
- Pentru concediul de odihnă, respectați minimul legal de 20 de zile lucrătoare pe an și reportul de 18 luni.

## 1. Creați planul

- Deschideți **Concediu → Configurare → Planuri de acumulare**.

![Lista planurilor de acumulare](images/acu_lista.png)

Pachetul pentru România adaugă un plan cu nume în engleză. Planul acordă 20 de zile pe an, cu report valabil 18 luni. Modificați numărul dacă angajatul are dreptul la mai multe zile.

- Apăsați **Nou(ă)**.
- Completați **Titlu** și selectați **Tip timp**.

## 2. Configurați planul

- La **Când este acumulat timpul?**, selectați începutul sau sfârșitul perioadei.
- Dacă ați ales sfârșitul, răspundeți la **Se bazează pe timpul lucrat?**.
- La întrebarea despre timpul neutilizat, selectați reportul sau pierderea.
- Selectați când are loc reportul sau resetarea.

:::{warning}
Pentru concediul de odihnă, selectați reportul, nu pierderea. Nu activați calculul după timpul lucrat: concediul medical și maternitatea se consideră perioade lucrate.
:::

Data poate fi **La începutul anului**, **La data alocării** sau o **Dată personalizată**.

![Planul nou cu acumulare la sfârșitul perioadei și report la începutul anului](images/acu_plan.png)

## 3. Adăugați un reper

Reperul (nivelul) spune cât acumulează angajatul și de când.

- Apăsați **Creează un reper**.
- La frecvența de acumulare, completați cantitatea, de exemplu 1,75 zile.
- Selectați ritmul, de exemplu **Lunar**, și ziua din lună.
- La **Acest reper va fi atins**, selectați **La crearea alocării** sau **După** un număr de zile, luni ori ani.

:::{important}
Fiecare reper are propria regulă de report, implicit **Pierdut (resetat)**. Pentru report, selectați **Reportat** la fiecare reper.
:::

- La **Reportat**, puteți limita numărul de zile și valabilitatea zilelor reportate.
- Dacă este nevoie, definiți un plafon anual sau un plafon de sold.
- Apăsați **Salvează**.

![Fereastra reperului cu 1,75 zile lunar și report nelimitat](images/acu_reper.png)

## 4. Adăugați repere pentru vechime

- Apăsați **Adăugați un reper**, de exemplu 2 zile lunar după 3 ani.
- De la al doilea reper, selectați în plan când trece angajatul la noul nivel.

Opțiunile sunt **Imediat** și **După această perioadă de acumulare**. Valorile din exemplu nu sunt o regulă: durata concediului este cea din contractul de muncă.

![Planul cu două repere: unul imediat și unul după 3 ani](images/acu_repere.png)

## 5. Alocați planul unui angajat

- Deschideți **Concediu → Management → Alocări** și apăsați **Nou(ă)**.
- Selectați **Angajat**, **Tip timp** și **Plan de acumulare**.
- Completați **Dată început**. Lăsați **Rulează până la** necompletat pentru o alocare fără sfârșit.
- Salvați și apăsați **Validează**.

![Alocare în starea De aprobat, cu butonul Validează încadrat](images/acu_validare.png)

Odoo actualizează zilele acumulate printr-o sarcină automată, o dată pe zi. Numărul poate fi zero imediat după validare.

![Alocare aprobată cu plan de acumulare și 19,02 zile acumulate](images/acu_alocare.png)

Prima perioadă se calculează proporțional dacă alocarea începe în mijlocul ei.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Mai mulți angajați folosesc același plan | Folosiți **Alocare de grup nouă** și selectați planul. |
| Nu puteți șterge planul | Ștergeți sau anulați întâi alocările care îl folosesc. |

Vedeți și articolele [Configurare tipuri de concediu](configurare-tipuri-de-concediu.md) și [Aprobare cerere de concediu](aprobare-cerere-de-concediu.md).

**Proces:** RU006
