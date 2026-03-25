# {{ cookiecutter.project_name }}

Authentication and ERP solution for {{ cookiecutter.project_name }}.

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)
- Git

## Setup

### 1. Initialize Submodules

The project uses the Odoo Community source code as a submodule. Ensure it is initialized:

```bash
git submodule update --init --recursive
```

{% if cookiecutter.use_enterprise == 'y' %}
### 2. Enterprise Source

The `enterprise` directory should contain the Odoo Enterprise source code. 
If it was not cloned during generation, clone it now:

```bash
git clone {{ cookiecutter.enterprise_repo_url }} enterprise --branch {{ cookiecutter.odoo_version }} --depth 1
```
{% endif %}

### 3. Build and Run (Docker)

{% if cookiecutter.use_docker == 'y' %}
Using Docker Compose for development:

```bash
# Build the images
docker-compose -f docker-compose.local.yml build

# Start the containers
docker-compose -f docker-compose.local.yml up
```

The Odoo instance will be available at `http://localhost:8069`.

For production:

```bash
docker-compose -f docker-compose.production.yml up -d
```
{% else %}
### 3. Local Installation (Non-Docker)

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run Odoo:
   ```bash
   python3 odoo/odoo-bin -c conf/local.conf
   ```
{% endif %}

## Directory Structure

- `/src/custom_addons`: Your custom modules.
- `/odoo`: Odoo Community source.
- `/enterprise`: Odoo Enterprise source.
- `/third-party`: External modules.
- `/conf`: Odoo configuration files.
- `/compose`: Docker Compose configurations.

## Development

- **Addons Path**: The configuration automatically loads addons from `src/custom_addons`, `third-party`, `enterprise` (if present), and `odoo/addons`.
- **Database**: The default database user/password is `{{ cookiecutter.project_slug }}`.

