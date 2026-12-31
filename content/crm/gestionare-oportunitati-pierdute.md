# Gestionare oportunități pierdute

Când o vânzare nu se încheie, marcați oportunitatea ca pierdută și notați motivul. Motivele vă arată de ce pierdeți vânzări.

## Înainte de a începe

- Aplicația **CRM** este instalată.
- Pentru a configura motivele, aveți drepturi de administrator de vânzări.

## 1. Deschideți motivele de pierdere

Deschideți **CRM → Configurare → Flux de activitate → Motivele pierderii**.

![Lista motivelor de pierdere, cu butonul Nou(ă)](images/pie_01_motive.png)

## 2. Adăugați sau modificați un motiv

- Apăsați **Nou(ă)** și introduceți descrierea motivului.
- Apăsați **Salvează**.

![Motiv nou introdus în listă, cu butonul Salvează](images/pie_02_motiv_nou.png)

Pentru un motiv existent, apăsați rândul, modificați textul și apăsați **Salvează**.

## 3. Marcați oportunitatea ca pierdută

- Deschideți oportunitatea.
- Apăsați **Pierdut(ă)**.

![Formularul oportunității, cu butonul Pierdut(ă)](images/pie_03_pierdut.png)

- Selectați motivul.
- Opțional, scrieți explicația la **Notă închidere**.
- Apăsați **Marchează ca pierdută**.

![Fereastra Marchează drept pierdut, cu motivul, nota și butonul de confirmare](images/pie_04_motiv.png)

Odoo arhivează oportunitatea, pune probabilitatea la 0% și afișează banda roșie **Pierdut(ă)**.

## 4. Găsiți oportunitățile pierdute

- Deschideți **CRM → Vânzări → Oportunitățile mele**.
- Dacă vreți oportunitățile tuturor agenților, ștergeți filtrul **Oportunitățile mele** din bara de căutare.
- Deschideți lista filtrelor și selectați **Pierdut(ă)**.

![Filtrul Pierdut(ă) activ și oportunitatea pierdută în flux](images/pie_05_filtru.png)

## 5. Restabiliți o oportunitate pierdută

- Deschideți oportunitatea pierdută.
- Apăsați **Restabiliți**.

![Oportunitatea pierdută, cu butonul Restabiliți și banda roșie](images/pie_06_restabilire.png)

Oportunitatea revine în flux, în etapa în care era. Odoo șterge motivul pierderii și recalculează probabilitatea.

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Nu găsiți motivul potrivit. | Creați motivul din lista **Motivele pierderii**, apoi marcați oportunitatea. |
| Vreți să vedeți pierderile pe motive. | Cu filtrul **Pierdut(ă)** activ, grupați după **Motivul pierderii**. |

**Proces:** CR003
