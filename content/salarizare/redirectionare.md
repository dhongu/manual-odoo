# Redirecționarea a 3,5% din impozit

Un salariat poate cere ca o parte din impozitul lui să ajungă la o entitate nonprofit sau la o bursă privată. Odoo calculează suma pe fluturaș și o trece în D112.

Salariatul poate redirecționa cel mult 3,5% din impozitul pe salariu. Încheie un înscris cu angajatorul, care trebuie să fie de acord. Opțiunea este valabilă cel mult 2 ani fiscali consecutivi, pentru aceiași beneficiari. Apoi se poate reînnoi. Salariatul poate renunța sau poate schimba beneficiarii oricând. Pentru același salariu și aceeași perioadă, salariatul nu mai depune formularul 230.

## Înainte de a începe

- Aveți cererea semnată a salariatului și acordul companiei.
- Entitatea figurează în Registrul ANAF al entităților și unităților de cult. Repetați verificarea la fiecare plată.
- Aveți drepturi de utilizator în Stat de plată.

Impozitul se reține integral. Netul salariatului nu se schimbă.

## Adăugați redirecționarea

- Deschideți **Stat de plată → Angajați → Redirecționare 3,5% din impozit**.
- Apăsați **Nou**.

![Lista redirecționărilor, cu butonul Nou încadrat](images/red_lista.png)

- Alegeți **Angajat** și **Tipul beneficiarului**.
- Scrieți denumirea în **Beneficiar** și codul fiscal în **CIF**, doar cifre, fără RO.
- Scrieți **Cota din impozit (%)**: 1 sau 2 pentru o entitate.
- Completați **Se aplică de la** și **Se aplică până la**.

![Formularul redirecționării, cu angajatul, tipul, beneficiarul, CIF-ul, cota și perioada încadrate](images/red_formular.png)

:::{important}
Câmpul cotei pornește de la 3,5. La o entitate, schimbați-l, altfel Odoo nu salvează.
:::

:::{important}
Completați mereu data de sfârșit. Fără ea, redirecționarea se aplică fără limită.
:::

Verificați cu atenție CIF-ul. Odoo îl acceptă și greșit, iar D112 îl respinge abia la generarea fișierului.

Pentru o bursă privată, alegeți **Bursă privată**. Completați CNP-ul beneficiarului, numărul și data contractului, apoi cota, cel mult 3,5.

Legea permite mai mulți beneficiari. Odoo acceptă cel mult o entitate și o bursă în aceeași perioadă. Cotele lor însumate nu depășesc 3,5.

Legea permite până la 3,5% și pentru o singură entitate. În Odoo, cota unei entități este doar 1 sau 2. Pentru o cotă de 3,5% către o entitate, nu acceptați cererea prin Odoo. Salariatul poate folosi formularul 230.

:::{important}
Odoo generează D112 pentru o bursă doar dacă există și o entitate. Este o limită a programului, nu a legii.
:::

Beneficiarul bursei nu poate fi rudă sau afin până la gradul al IV-lea.

## Pregătiți nota contabilă

Faceți acest pas o singură dată. Conturile pot lipsi de pe regulă.

- Deschideți **Stat de plată → Configurare → Salariu → Reguli**.
- Deschideți regula **Impozit redirecționat către beneficiari**, apoi fila **Contabilitate**.
- La **Cont de Debit**, alegeți 4441. La **Cont de Credit**, alegeți 462.

![Regula de redirecționare, cu fila Contabilitate și cele două conturi încadrate](images/red_regula.png)

Faceți acest pas înainte de validarea fluturașilor.

## Verificați fluturașul

- Calculați fluturașul lunii, ca de obicei.
- Verificați linia **Impozit redirecționat către beneficiari**.
- Comparați suma cu impozitul înmulțit cu cota, rotunjit la leu.

În exemplu, impozitul este 690 lei și cota 2, deci linia arată 14 lei. **Salariu net** rămâne același.

![Fluturașul, cu impozitul, suma redirecționată și salariul net încadrate](images/red_fluturas.png)

Dacă adăugați redirecționarea după calcul, recalculați fluturașul cât este ciornă.

## Verificați nota contabilă

La validare, nota lunii primește două linii în plus: debit 444100 și credit 462100, cu suma redirecționată.

![Nota fluturașului, cu cele două linii ale redirecționării încadrate](images/red_nota.png)

Nota nu desparte suma pe beneficiari. Țineți această evidență separat.

## Declarați în D112

- Calculați și validați declarația lunii, ca în [Declarația 112](declaratia-112.md).
- Apăsați **Generează XML**.

![Declarația D112, cu totalul impozitului și butonul Generează XML încadrate](images/red_d112.png)

**Total impozit venit** arată impozitul întreg, aici 690 lei. Suma redirecționată scade impozitul de plată numai în fișierul XML: aici 676 lei.

:::{important}
Ecranul declarației nu arată beneficiarul. Verificați în fișierul XML denumirea, CIF-ul, cota și suma.
:::

Odoo preia redirecționarea când adaugă linia angajatului în declarație. Dacă o schimbați, apăsați **Resetează**, ștergeți linia și apăsați **Calculează**.

## Plătiți beneficiarii

Plătiți fiecare beneficiar din bancă, cu suma lui. Plata închide contul 462. Odoo nu face această plată și nu verifică registrul entităților.

Plătiți beneficiarul până la termenul impozitului: 25 a lunii următoare. La plata trimestrială, termenul este 25 a lunii de după trimestru.

Înainte de fiecare plată, verificați entitatea în registrul ANAF. Dacă nu figurează acolo, refuzați plata.

Pentru o bursă, salariatul prezintă contractul în 30 de zile de la încheiere. Lunar, prezintă justificativele până la termenul de plată al impozitului. Redirecționați cel mult suma plătită efectiv. Fără justificative la termen, dreptul se pierde.

## Probleme frecvente

| Ce vedeți | Ce faceți |
|---|---|
| Cota unei entități nonprofit este 1 sau 2 | Alegeți 1 sau 2. |
| Cotele însumează peste 3,5% | Micșorați cotele sau separați perioadele. |
| CIF-ul trebuie să conțină doar cifre | Ștergeți prefixul RO. |
| Redirecționarea se aplică pe cel mult 2 ani fiscali | Scurtați perioada. |
| Nota nu are liniile 444100 și 462100 | Completați conturile pe regulă. |

## Vezi și

- [Contabilizarea salariilor](contabilizare-salarii.md)
- [Declarația 112](declaratia-112.md)
