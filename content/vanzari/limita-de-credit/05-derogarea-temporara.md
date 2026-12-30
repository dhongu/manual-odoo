# Derogarea temporară de la limita de credit

Permiteți unui client să comande peste limită sau cu restanțe o perioadă scurtă. Odoo scoate singur excepția la termen.

## Înainte de a începe

- Aveți nevoie de dreptul **Modifică limite de credit** și de drepturi de facturare.
- Administratorul stabilește durata în **Vânzări → Configurare → Setări**, la **Ore până la expirarea permisiunii de vânzare peste credit**.

## 1. Permiteți vânzarea

- Deschideți **Contacte**, fișa firmei, pagina **Vânzări & Achiziții**.
- În secțiunea **Informație fiscală**, bifați **Permite vânzare peste credit?**.

Sub bifă apare **Resetare automată**.

## 2. Stabiliți expirarea

- Bifați **Resetare automată**. Odoo completează **Permite vânzare peste credit până la**.
- Dacă este nevoie, modificați data. Salvați.

![Fișa clientului cu Permite vânzare peste credit, Resetare automată și data expirării](../images/credit_09_partner_auto_reset.png)

Implicit, excepția durează 24 de ore. Dacă durata este 0 sau ștergeți data, excepția nu expiră.

O durată nouă din setări se aplică doar bifărilor făcute după salvare.

## 3. Verificați scoaterea excepției

Odoo verifică din oră în oră. După termen, scoate ambele bife și lasă pe client nota:

**„„Permite vânzare peste credit?” a fost scoasă automat: data stabilită pentru ea a trecut.”**

## Cazuri speciale

| Situație | Ce faceți |
|---|---|
| Doriți o excepție permanentă. | Lăsați nebifată **Resetare automată**. |
| Scoateți manual **Permite vânzare peste credit?**. | Odoo golește și **Resetare automată** și data. |
