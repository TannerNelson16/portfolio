# 💼 Tanner Nelson's Master-Level Electrical Engineering Portfolio

The professional electrical engineering portfolio of **Tanner Nelson**. Showcases academic projects, embedded controller architectures, custom VLSI pedaling layouts, and system telemetry dashboards.

---

## 🔬 Core Features & Architecture
### 🌟 Portfolio highlights
* **Interactive Engineering Grid**: Showcases project details, CAD schematics, and links to actual code repositories (e.g. Analog VLSI Distortion Pedals, Morse Receivers, and the SNUFF fire fighting robot).
* **Master's Academic Timeline**: Tracks Tanner's progress at Weber State University, including his B.S. in Electrical Engineering (August 2019) and anticipated Master's degree (April 2026).
* **Glassmorphic UI Canvas**: Sleek, modern responsive design featuring responsive project cards and direct contact links.

---

## 🛠️ Technology Stack & Environment
* **Core Technologies**: Flask (Python), HTML5, CSS3, Jinja templates
* **Deployment Workspace**: NelsonServer private self-hosted infrastructure.

---

## 📦 Setup & Local Installation
1. Install Flask package: `pip install flask`
2. Start portfolio website server: `python3 portfolio.py`
3. View project cards and resume grids in your web browser.

---

## 📡 NelsonServer Dual-Push Configuration

This repository is permanently configured with a dual-remote pipeline:
* **Local Bare Server Repository**: `/srv/git/portfolio.git`
* **GitHub Repository**: `git@github.com:TannerNelson16/portfolio.git`

### Unified Push
Whenever you make commits, a single:
```bash
git push origin main
```
instantly synchronizes your codebase with **both** your local private server and your GitHub account at the same time!

*All private configuration credentials (`.env`), databases, and large media files are completely isolated locally via `.gitignore` shields, ensuring only pristine source code reaches GitHub.*
