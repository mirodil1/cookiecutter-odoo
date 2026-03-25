FROM python:3.10-slim-bullseye

# Install system dependencies for Odoo
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    build-essential \
    libxml2-dev \
    libxslt1-dev \
    libldap2-dev \
    libsasl2-dev \
    libtiff5-dev \
    libjpeg62-turbo-dev \
    libopenjp2-7-dev \
    zlib1g-dev \
    libfreetype6-dev \
    liblcms2-dev \
    libwebp-dev \
    libharfbuzz-dev \
    libfribidi-dev \
    libxcb1-dev \
    libpq-dev \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt

# Copy requirements
COPY requirements.txt .
# Ensure the odoo requirements file is available for the recursive install
# Note: This requires the odoo submodule to be initialized
COPY odoo/requirements.txt odoo/requirements.txt

RUN pip install -r requirements.txt

# Create odoo user and directories
RUN useradd -m -d /var/lib/odoo -s /bin/bash odoo \
    && mkdir -p /etc/odoo \
    /mnt/extra-addons \
    /opt/odoo \
    /opt/enterprise \
    /opt/third-party \
    /opt/src \
    && chown -R odoo:odoo /etc/odoo /mnt /opt

# Set environment variables
ENV ODOO_RC /etc/odoo/odoo.conf
ENV PATH /opt/odoo:$PATH

# Expose Odoo services
EXPOSE 8069 8071 8072

# Default entrypoint/command
COPY ./compose/local/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh
ENTRYPOINT ["/entrypoint.sh"]
CMD ["python3", "/opt/odoo/odoo-bin"]
