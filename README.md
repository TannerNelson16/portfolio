# Tanner Nelson Developer Portfolio

A premium, interactive developer portfolio. Exhibits active smart home projects, ESP-IDF hardware codebases, web portals, and system designs.

---

## 🚀 Key Features
* Tailored custom software architecture optimized for NelsonServer.
* Robust configuration models with clean environment variable fallback systems.
* Seamless integration with self-hosted bare repository networks and off-site cloud backups.

---

## 🛠️ Technology Stack
* **Core**: HTML5, Futuristic Glassmorphic CSS, Scroll-animations, Responsive nodes
* **Environment**: Linux Server deployment compatibility.

---

## 📦 Local Installation & Setup

1. Serve locally: `python3 -m http.server 8000`
2. Inspect custom project cards and details.

---

## 📡 NelsonServer Dual-Push Deployment Configuration

This repository is configured with **automatic local & cloud synchronization**! 

* **Local bare repository**: `/srv/git/portfolio.git`
* **GitHub remote**: `git@github.com:TannerNelson16/portfolio.git`

### Secure Dual-Push
Whenever you run `git push origin`, it instantly and securely uploads your commits to **both** your local private bare repository on NelsonServer and your off-site GitHub account in a single step!

```bash
git push origin main
```
*Your secrets, `.env` config credentials, and local databases are protected locally in your `.gitignore` shield, ensuring only clean source code reaches GitHub.*
