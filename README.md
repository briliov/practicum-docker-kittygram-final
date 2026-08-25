# Kittygram Final — Containerization & CI/CD Project

![Python](https://img.shields.io/badge/python-black?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-black.svg?style=for-the-badge&logo=django&logoColor=3CB371)
![DRF](https://img.shields.io/badge/DRF-black?style=for-the-badge&logo=django&logoColor=red)
![NodeJS](https://img.shields.io/badge/node_js-black?style=for-the-badge&logo=nodedotjs&logoColor=5FA04E)

![JWT](https://img.shields.io/badge/JWT-black?style=for-the-badge&logo=jsonwebtokens&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger-black?style=for-the-badge&logo=swagger&logoColor=85EA2D)
![OpenAPI Initiative](https://img.shields.io/badge/OpenAPI-black?style=for-the-badge&logo=openapiinitiative&logoColor=white)
![Redoc](https://img.shields.io/badge/Redoc-black?style=for-the-badge&logo=googledocs&logoColor=white)

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-black?style=for-the-badge&logo=postgresql&logoColor=4169E1)
![Nginx](https://img.shields.io/badge/nginx-black?style=for-the-badge&logo=nginx&logoColor=009639)
![Docker](https://img.shields.io/badge/Docker-black?style=for-the-badge&logo=Docker&logoColor=2496ED)

![pytest](https://img.shields.io/badge/pytest-black.svg?style=for-the-badge&logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GITHUB_ACTIONS-black?style=for-the-badge&logo=GITHUB&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-black.svg?style=for-the-badge&logo=gnometerminal&logoColor=1E90FF)

![Git](https://img.shields.io/badge/git-black.svg?style=for-the-badge&logo=git&logoColor=orange)
![Markdown](https://img.shields.io/badge/markdown-%23000000.svg?style=for-the-badge&logo=markdown&logoColor=white)

Kittygram Final is a hands-on project focused on the containerization and automated deployment of a social network platform for pet lovers. The stack combines a Django REST Framework backend, a React frontend, and an Nginx gateway, fully orchestrated inside Docker containers and managed seamlessly with a GitHub Actions CI/CD pipeline.

## Repository Structure

```text
kittygram_final
├── .env.example               # Environment variables template file
├── .github
│   └── workflows
│       └── main.yml           # Core GitHub Actions workflow file
├── .gitignore                 # Untracked file rules for Git
├── README.md                  # Main documentation file
├── backend                    # Django backend application codebase
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── README.md
│   ├── cats
│   ├── kittygram_backend
│   ├── manage.py
│   └── requirements.txt
├── docker-compose.production.yml # Production Docker Compose ecosystem configuration
├── docker-compose.yml         # Local Docker Compose development layout
├── frontend                   # React frontend application codebase
│   ├── .dockerignore
│   ├── .gitignore
│   ├── Dockerfile
│   ├── README.md
│   ├── package-lock.json
│   ├── package.json
│   ├── public
│   └── src
├── nginx                      # Gateway server Nginx configurations
│   ├── Dockerfile
│   └── nginx.conf
└── tests.yml                  # Assignment verification data file for platform testing
```

## Deployment Architecture

The system is deployed on a remote cloud server operating adjacent to the previously configured **Taski** platform.

* **External Nginx (Reverse Proxy):** Installed natively on the server instance. It handles incoming traffic and dispatches requests to their respective destinations based on domain bindings:
  * Traffic bound for Taski drops straight into its respective container.
  * Traffic bound for Kittygram routes directly into the local Kittygram internal `nginx` container (Gateway).
* **Kittygram Microservices:** Running inside an isolated Docker network using three dedicated nodes:
  * `gateway` (`nginx`) — Distributes production frontend static bundles and proxies API/admin traffic to the backend.
  * `backend` — A WSGI application running Django REST Framework.
  * `frontend` — A Single Page Application (SPA) powered by React.
  * `db` (`Postgres`) — A relational system hosting all database instances.

## Docker Container Specifications

The application uses standard Docker configurations mapping out the following layout:

| Service Name | Docker Image Name | Container Context |
| :--- | :--- | :--- |
| `gateway` | `kittygram_gateway` | Internal infrastructure route traffic proxy (Nginx) |
| `backend` | `kittygram_backend` | Core logic Django REST Framework API engine |
| `frontend` | `kittygram_frontend` | Client-facing interface delivery application (React) |
| `db` | `postgres:13` | Relational storage cluster (PostgreSQL) |

### Shared Docker Volumes

Three explicit named volume mounts guarantee state preservation and cross-container communication:

* **`static`**: Aggregates frontend and backend presentation static components. Granted shared context to `backend`, `frontend`, and `gateway` containers so Nginx can natively process files.
* **`media`**: Manages volatile uploads provided by users. Mounted to `backend` for storage processing and to `gateway` for high-performance delivery.
* **`pg_data`**: Isolated mount restricted exclusively to the `db` layer to safeguard data records.

## Automated Verification Integration

To successfully pass the platform's test validation checks, you are required to create a `tests.yml` configuration sheet inside your project's root folder.

### Configuration Template for `tests.yml`

```yaml
repo_owner: nexordon
kittygram_domain: https://nexordon.servepics.com
taski_domain: https://nexordon.work.gd
dockerhub_username: nexordon
vm_name: r-backend-vm-627627
```

> **Important:** Prior to submission, make sure to copy your actual automated actions script from `.github/workflows/main.yml` into a root file explicitly named `kittygram_workflow.yml`. Automated remote tests rely on this file path for validation.

## Local Launch using Docker Compose

1. Clone your instance from the repository:

```bash
   git clone <your_repository_url>
   cd kittygram_final
```

1. Establish a `.env` instance file in the `backend/` directory to coordinate configuration credentials:

```env
    POSTGRES_USER=django_user
    POSTGRES_PASSWORD=my_secure_password
    POSTGRES_DB=django_db
    DB_HOST=db
    DB_PORT=5432
    DEBUG_STATUS=True
    SECRET_KEY=django_secret_key
    ALLOWED_HOSTS=localhost,127.0.0.1,gateway
```

1. Trigger automated image builds and initialization in background mode:

```bash
    docker compose up -d --build
```

1. Process database schema initialization and capture assets directly within the live backend node:

```bash
    docker compose exec backend python manage.py migrate
```

## CI/CD Pipeline (GitHub Actions)

Any update committed to the `main` tracking branch fires up an automated pipeline running through the following operations:

1. **Linter code checking:** Evaluates python standards via PEP8 style checks (`flake8`).
2. **Automated Unit Testing:** Executes internal verification procedures for backend and frontend units.
3. **Container Image Distribution:** Builds container snapshots and sends them straight to Docker Hub repositories:
   * `<username>/kittygram_backend`
   * `<username>/kittygram_frontend`
   * `<username>/kittygram_gateway`
4. **Automated Server Update:** Pushes fresh service images live on the production server via Docker Compose and fires a status update to Telegram.

## Server Maintenance Practices

Before processing active releases, run these server commands to wipe accumulated cache storage, vacuum records, and liberate active disk space:

```bash
# Clean application and system manager dependency caches
npm cache clean --force
sudo apt clean

# Clean system log storage tracks older than 24 hours
sudo journalctl --vacuum-time=1d

# Evacuate stale detached Docker artifacts (containers, images, networks)
sudo docker system prune -af
```

## Checklist Before Task Submission

* Written clean Dockerfiles for backend, frontend, and gateway services.
* Fully mapped and tested the `docker-compose.production.yml` configuration (including volumes and environment injections).
* Configured internal Nginx rules to cleanly proxy API calls and admin operations.
* Duplicated the working deployment workflow to a root `kittygram_workflow.yml` path.
* Confirmed that Taski and Kittygram domains load securely according to specifications in `tests.yml`.
