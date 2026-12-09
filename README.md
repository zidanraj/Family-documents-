<div align="center">

# 👑 RAJ DOCUMENTS

### *Your Family's Private Vault — Secure, Elegant, Always Online*

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://mongodb.com)
[![Cloudinary](https://img.shields.io/badge/Cloudinary-Storage-3448C5?style=for-the-badge&logo=cloudinary&logoColor=white)](https://cloudinary.com)
[![Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://render.com)

*A private, password-protected family document archive — built with a dark-luxury 3D interface, live camera capture, and cloud storage that never sleeps.*

</div>

---

## ✨ Overview

**RAJ DOCUMENTS** is a personal family vault built for four members:

<div align="center">

| 🧔 ZIDAN | 👦 ARIZ | 👴 GULAM | 👩 AAYSHA |
|:---:|:---:|:---:|:---:|
| `#00d4ff` Cyan | `#00ff88` Emerald | `#9d4edd` Violet | `#ff006e` Rose |

</div>

Each member gets their own private gallery — upload from device, capture live via camera, search instantly, rename, and delete. Locked behind a single password. Hosted free. Lives forever in the cloud.

---

## 🎯 Features

```
🔐  Password-gated access          — single shared vault key
👑  4 member profiles              — color-coded, glowing 3D cards
📤  Upload from device             — images, PDFs, docs, video
📷  Live camera capture            — snap directly from browser
🔍  Real-time search               — instant filter by document name
✏️  Rename documents               — inline, no page reload
🗑️  Delete with confirmation        — clean removal from cloud
☁️  Persistent cloud storage        — survives restarts & redeploys
🌙  Dark luxury 3D UI              — glow, glassmorphism, tilt effects
🆓  100% free to run               — no paid tier required
```

---

## 🧱 Tech Stack

| Layer | Technology | Why |
|---|---|---|
| **Backend** | Flask (Python) | Lightweight, fast to ship |
| **File Storage** | Cloudinary | Free forever, CDN-backed, survives redeploys |
| **Metadata DB** | MongoDB Atlas | Free 512MB cluster, persistent |
| **Server** | Gunicorn | Production WSGI server |
| **Hosting** | Render | Free web service tier |
| **Uptime** | UptimeRobot | Free pinger — keeps the service awake 24/7 |
| **Frontend** | Vanilla JS + CSS3 | No framework bloat, full 3D control |

---

## 📁 Project Structure

```
raj-documents/
├── app.py                 → Flask app, routes, Cloudinary + Mongo logic
├── wsgi.py                → Production entry point for Gunicorn
├── requirements.txt       → Python dependencies
├── render.yaml            → Render deployment blueprint
├── .env.example           → Template for local environment variables
└── templates/
    ├── login.html         → Password gate, animated starfield UI
    ├── index.html         → 4-member selection dashboard
    └── member.html        → Document grid, upload/camera/search/CRUD
```

---

## ⚙️ Environment Variables

Set these in **Render → Dashboard → Environment**, not in code:

| Variable | Description | Source |
|---|---|---|
| `APP_PASSWORD` | Master password to unlock the vault | You choose |
| `SECRET_KEY` | Flask session signing key | You choose (random string) |
| `MONGO_URI` | MongoDB Atlas connection string | [mongodb.com/atlas](https://mongodb.com/cloud/atlas/register) |
| `CLOUDINARY_CLOUD_NAME` | Cloudinary account identifier | [cloudinary.com](https://cloudinary.com/users/register/free) |
| `CLOUDINARY_API_KEY` | Cloudinary API key | Cloudinary Dashboard |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret | Cloudinary Dashboard |

> 🔒 Never commit `.env` to GitHub. Add it to `.gitignore`.

---

## 🚀 Deployment Guide

### 1️⃣ Push to GitHub
```bash
git init
git add .
git commit -m "RAJ DOCUMENTS — initial deploy"
git remote add origin https://github.com/yourusername/raj-documents.git
git push -u origin main
```

### 2️⃣ Deploy on Render
1. Go to [render.com](https://render.com) → **New Web Service**
2. Connect your GitHub repo
3. Build Command → `pip install -r requirements.txt`
4. Start Command → `gunicorn wsgi:app --workers 2 --bind 0.0.0.0:$PORT`
5. Add all 6 environment variables from the table above
6. Click **Deploy** 🎉

### 3️⃣ Keep it alive 24/7
Render's free tier sleeps after 15 minutes of inactivity.

1. Go to [uptimerobot.com](https://uptimerobot.com) → create free account
2. Add a new **HTTP(s) Monitor**
3. Paste your Render URL, set interval to **5 minutes**
4. Done — your vault never sleeps again

---

## 🖥️ Local Development

```bash
# clone
git clone https://github.com/yourusername/raj-documents.git
cd raj-documents

# install dependencies
pip install -r requirements.txt

# set up environment
cp .env.example .env
# fill in your actual values inside .env

# run
python app.py
```

Visit `http://localhost:5000` 🚀

---

## 🎨 Design Philosophy

> *Family archives don't have to look like a government portal.*

RAJ DOCUMENTS leans into a **dark, glowing, 3D-tilt aesthetic** — every member has their own neon identity, cards float and react to your cursor, and uploads feel instant. It's built to feel less like a filing cabinet and more like a private gallery that belongs to the people it was made for.

---

<div align="center">

### 🔒 Built private. Built to last. Built for family.

**RAJ DOCUMENTS**

</div>
