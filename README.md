# 🔒 Atelier SonarQube - Analyse de Sécurité Python

## 📋 Description

Ce projet est un atelier pratique d'analyse de la qualité et de la sécurité du code Python en utilisant :
- **SonarQube Community Edition** (analyse statique)
- **Bandit** (scanner de sécurité Python)

L'objectif est de détecter, comprendre et corriger les vulnérabilités courantes dans une application Flask.

---

## 🎯 Objectifs de l'atelier

1. Déployer SonarQube Community avec Docker
2. Configurer et exécuter une analyse statique sur un projet Python
3. Interpréter les métriques : Bugs, Code Smells, Vulnerabilities, Security Hotspots
4. Corriger les problèmes de sécurité détectés
5. Comparer SonarQube et Bandit
6. Valider une Quality Gate

---

## 🛠️ Prérequis

- Docker & Docker Compose
- Python 3.8+
- Git
- SonarScanner CLI

---

## 🚀 Installation

### 1. Cloner le repository

```bash
git clone https://github.com/ChaymaEl23/atelier-sonarqube-python.git
cd atelier-sonarqube-python
```

### 2. Lancer SonarQube avec Docker

```bash
docker-compose up -d
```

Accéder à l'interface : http://localhost:9000
- Login : `admin`
- Password : `Admin@2025Secure` 

### 3. Installer les dépendances Python

```bash
cd python-demo
pip install -r requirements.txt
```

### 4. Installer Bandit

```bash
pip install bandit
```

---

## 🔍 Analyses

### Analyse avec SonarQube

```bash
cd python-demo
sonar-scanner
```

### Analyse avec Bandit

```bash
# Rapport dans le terminal
bandit -r app.py


# Rapport JSON
bandit -r app.py -f json -o bandit_report.json
```

---

## 🐛 Vulnérabilités Détectées

### Code Vulnérable (`app_vulnerable.py`)

| # | Type | Ligne | Vulnérabilité | SonarQube | Bandit |
|---|------|-------|---------------|-----------|--------|
| 1 | Security Hotspot | - | CSRF non protégé | ✅ | ❌ |
| 2 | Vulnerability | 33, 45 | SQL Injection | ❌ | ✅ |
| 3 | Vulnerability | 43 | Hash MD5 faible | ❌ | ✅ |
| 4 | Vulnerability | 83 | Command Injection (shell=True) | ❌ | ✅ |
| 5 | Vulnerability | 121 | Pickle RCE | ❌ | ✅ |
| 6 | Vulnerability | 14 | Secret hardcodé | ❌ | ✅ |
| 7 | Security Hotspot | 143 | Debug mode activé | ❌ | ✅ |


---

## 📊 Résultats

### Avant Correction (app_vulnerable.py)
- **Quality Gate** : Failed ❌
- **Security Hotspots** : 1 (CSRF)
- **Bandit High** : 3-5 vulnérabilités
- **Bandit Medium** : 2-3 vulnérabilités

### Après Correction (app.py)
- **Quality Gate** : Passed ✅
- **Security Hotspots** : 0
- **Bandit High** : 0 ✅
- **Bandit Medium** : 0 ✅
- **Bandit Low** : 3 (avertissements mineurs)

**Amélioration** : 100% des vulnérabilités critiques éliminées

---

## 📸 Captures d'écran - Analyse AVANT Correction

### 1. Vue d'ensemble - Analyse initiale (Quality Gate Failed)

![Analyse initiale overview](screenshots/01_analyse_initiale_overview.png)


![Scan initial overview](screenshots/01_scan_initial_overview.png)

---

### 2. Security Hotspots - Détection des points sensibles

![Security Hotspots liste](screenshots/02_security_hotspots_liste.png)



![Security Hotspots to review](screenshots/02_security_hotspots_to_review.png)



---

### 3. Détails des Security Hotspots

#### 3.1 Hotspot MD5 - Algorithme de hashing faible

![Hotspot MD5 detail](screenshots/03_hotspot_md5_detail.png)



#### 3.2 Hotspot CSRF - Cross-Site Request Forgery

![CSRF what is risk](screenshots/03b_csrf_what_is_risk.png)



![CSRF how to fix](screenshots/03c_csrf_how_to_fix.png)



#### 3.3 Hotspot Shell Injection - Command Injection

![Shell injection detail](screenshots/04_hotspot_shell_injection_detail.png)


---

### 4. Onglet Issues - Analyse des problèmes

![Issues aucun problème](screenshots/04_issues_aucun_probleme.png)



![Issues maintainability](screenshots/06_issues_maintainability.png)



---

### 5. Autres Security Hotspots détectés

![Hotspot others detail](screenshots/05_hotspot_others_detail.png)


---

## 📸 Captures d'écran - Analyse avec Bandit

### 6. Analyse Bandit - Résultats détaillés

![Bandit analyse terminal](screenshots/06_bandit_analyse_terminal.png)

## 🎓 Conclusion

### Ce que SonarQube Community **permet** :
✅ Détection des Security Hotspots (points sensibles à vérifier manuellement)  
✅ Détection des algorithmes cryptographiques faibles (MD5, SHA-1)  
✅ Détection de l'utilisation dangereuse de subprocess avec shell=True  
✅ Détection de l'utilisation de pickle (désérialisation non sécurisée)  
✅ Détection du mode debug activé en production  
✅ Analyse de la qualité du code (code smells, duplications)  
✅ Métriques de maintenabilité et fiabilité  
✅ Gratuit et open-source  


## 📚 Références

- [SonarQube Documentation](https://docs.sonarqube.org/)
- [Bandit Documentation](https://bandit.readthedocs.io/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/2.3.x/security/)
- [Python Security](https://python.readthedocs.io/en/stable/library/security_warnings.html)

---

## 👤 Auteur

**Chayma El Fathaoui**
- GitHub: [@ChaymaEl23](https://github.com/ChaymaEl23)
- Email: c.elfathaoui@mundiapolis.ma
- Université: Mundiapolis

---


## 🙏 Remerciements

Merci au professeur pour cet atelier pratique sur l'analyse de sécurité applicative et l'utilisation des outils d'analyse statique de code.

