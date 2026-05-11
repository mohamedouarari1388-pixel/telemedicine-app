# 🏥 TéléMéd — Plateforme de Télémédecine & Suivi Patient

> **Projet de Fin d'Études (PFE) — Module Gestion de Projets Informatiques**

Application médicale complète avec prise de RDV en ligne, consultations vidéo (Jitsi), dossier médical électronique, ordonnances numériques PDF, rappels de médicaments et tableau de bord médecin.

---

## 🏗️ Architecture

```
telemedicine-app/
├── backend/          # FastAPI + PostgreSQL (Personne 1 & 3)
│   └── app/
│       ├── main.py
│       ├── models/   # User, Appointment, MedicalRecord, Prescription
│       ├── schemas/  # Pydantic schemas
│       ├── routes/   # auth, users, appointments, medical_records, prescriptions, video
│       ├── services/ # Business logic
│       └── utils/    # JWT, password, PDF generator, email
├── frontend/         # Vue 3 + Tailwind CSS (Personne 2 & 4)
│   └── src/
│       ├── views/    # Login, Register, Patient/Doctor/Admin Dashboard, Video
│       ├── components/ # Navbar, Sidebar, Forms, VideoRoom
│       ├── stores/   # Pinia (auth, user)
│       ├── services/ # API axios, authService, videoService
│       └── router/
└── docker-compose.yml
```

---

## 🚀 Démarrage rapide (Docker — recommandé)

### Prérequis
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installé et démarré
- Git

### 1. Cloner / décompresser le projet

```bash
cd telemedicine-app
```

### 2. Lancer l'application

```bash
docker compose up --build
```

> ⏳ La première fois prend ~3-5 minutes (téléchargement des images + installation des dépendances)

### 3. Accéder à l'application

| Service | URL |
|---------|-----|
| **Frontend (Application)** | http://localhost:5173 |
| **Backend API** | http://localhost:8000 |
| **Documentation API (Swagger)** | http://localhost:8000/docs |

---

## 🔑 Comptes de démonstration

> Ces comptes sont créés automatiquement au démarrage.

| Rôle | Email | Mot de passe |
|------|-------|--------------|
| **Administrateur** | admin@telemed.ma | Admin@1234 |
| **Médecin (Généraliste)** | dr.benali@telemed.ma | Doctor@1234 |
| **Médecin (Cardiologue)** | dr.amrani@telemed.ma | Doctor@1234 |
| **Médecin (Dermatologue)** | dr.raji@telemed.ma | Doctor@1234 |
| **Patient** | patient@telemed.ma | Patient@1234 |
| **Patient** | sara@telemed.ma | Patient@1234 |

---

## 📱 Fonctionnalités par rôle

### 🧑‍💼 Patient
- ✅ Prise de rendez-vous en ligne (choix médecin, créneau, motif)
- ✅ Consultation vidéo via Jitsi Meet
- ✅ Consultation du dossier médical électronique (DME)
- ✅ Téléchargement des ordonnances en PDF
- ✅ Gestion des rappels de médicaments (heures personnalisables)

### 👨‍⚕️ Médecin
- ✅ Tableau de bord avec statistiques d'activité
- ✅ Gestion des consultations (démarrer, terminer, noter)
- ✅ Création et mise à jour des dossiers médicaux
- ✅ Émission d'ordonnances numériques signées (PDF + QR code)
- ✅ Vue de toutes ses consultations

### ⚙️ Administrateur
- ✅ Gestion de tous les utilisateurs (activer/désactiver)
- ✅ Vue de tous les rendez-vous de la plateforme
- ✅ Statistiques et indicateurs de performance
- ✅ Tableau de bord de conformité sécurité

---

## 🔧 Démarrage sans Docker (développement)

### Backend

```bash
cd backend

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Configurer la base de données (PostgreSQL requis)
# Modifier DATABASE_URL dans app/config.py ou créer un .env

# Lancer le serveur
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend

# Installer les dépendances
npm install

# Lancer le serveur de développement
npm run dev
```

---

## 🎥 Consultations vidéo

Les consultations vidéo utilisent **Jitsi Meet** (open-source, gratuit).

**Comment ça marche :**
1. Le patient prend un RDV → une salle unique est créée automatiquement
2. Au moment du RDV, patient et médecin cliquent sur "Rejoindre / Démarrer"
3. Si Jitsi s'intègre directement → consultation dans l'app
4. Si bloqué par le navigateur → lien direct "Ouvrir Jitsi Meet" fourni

---

## 📄 Ordonnances PDF

Chaque ordonnance émise par un médecin génère automatiquement :
- Un **PDF professionnel** avec en-tête, médicaments, dosages
- Une **signature électronique** avec horodatage
- Un **QR code** d'authenticité (hash SHA-256)
- Téléchargeable via `/api/prescriptions/{id}/pdf`

---

## 🔒 Sécurité

- **JWT** pour l'authentification (expiration 24h)
- **Bcrypt** pour le hachage des mots de passe
- **RBAC** (Role-Based Access Control) sur toutes les routes
- **CORS** configuré pour les origines autorisées
- **TLS** en production (configurer un reverse proxy Nginx)

---

## 📡 API Endpoints principaux

```
POST   /api/auth/register          Inscription
POST   /api/auth/login             Connexion (→ JWT)
GET    /api/auth/me                Profil courant

GET    /api/users/doctors          Liste des médecins
GET    /api/users/                 Tous les utilisateurs (admin)
GET    /api/users/stats            Statistiques (admin)

POST   /api/appointments/          Créer un RDV
GET    /api/appointments/          Mes RDV
POST   /api/appointments/{id}/cancel    Annuler
POST   /api/appointments/{id}/complete  Terminer (médecin)

POST   /api/medical-records/             Créer un dossier (médecin)
GET    /api/medical-records/patient/{id} Dossier patient

POST   /api/prescriptions/         Émettre une ordonnance (médecin)
GET    /api/prescriptions/         Mes ordonnances
GET    /api/prescriptions/{id}/pdf Télécharger PDF

POST   /api/medical-records/reminders   Créer rappel
GET    /api/medical-records/reminders/me Mes rappels

GET    /api/video/room/{appointment_id}  Config salle vidéo
```

Documentation complète : **http://localhost:8000/docs**

---

## 🛠️ Stack technologique

| Couche | Technologie |
|--------|-------------|
| Backend | FastAPI (Python 3.11) |
| Base de données | PostgreSQL 15 |
| ORM | SQLAlchemy 2.0 |
| Auth | JWT (python-jose) + Bcrypt |
| PDF | ReportLab |
| Vidéo | Jitsi Meet (WebRTC) |
| Frontend | Vue 3 (Composition API) |
| State | Pinia |
| Routing | Vue Router 4 |
| Style | Tailwind CSS 3 |
| HTTP client | Axios |
| Conteneurs | Docker + Docker Compose |

---

## 👥 Répartition du travail (PFE)

| Personne | Responsabilité | Fichiers |
|----------|----------------|----------|
| **P1** | Backend Auth + DB | `models/user.py`, `routes/auth.py`, `routes/users.py`, `services/auth_service.py`, `utils/jwt.py`, `utils/password.py` |
| **P2** | Frontend Vue.js | `views/`, `components/Navbar.vue`, `components/Sidebar.vue`, `stores/`, `router/` |
| **P3** | Fonctionnalités médicales | `models/appointment.py`, `models/medical_record.py`, `models/prescription.py`, `routes/appointments.py`, `routes/medical_records.py`, `routes/prescriptions.py`, `utils/pdf_generator.py` |
| **P4** | Vidéo + Docker + Notifications | `routes/video.py`, `services/video_service.py`, `services/notification_service.py`, `utils/email_sender.py`, `components/VideoRoom.vue`, `views/VideoConsultation.vue`, `docker-compose.yml` |

---

## ❓ Résolution de problèmes

**Port déjà utilisé :**
```bash
docker compose down
docker compose up --build
```

**Réinitialiser la base de données :**
```bash
docker compose down -v
docker compose up --build
```

**Voir les logs :**
```bash
docker compose logs backend
docker compose logs frontend
```

**Accès API Swagger :** http://localhost:8000/docs
