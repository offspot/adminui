FROM alpine:3.24
LABEL org.opencontainers.image.source=https://github.com/offspot/adminui

RUN apk add --no-cache curl dumb-init yaml python3
COPY pyproject.toml README.md /src/
WORKDIR /src
RUN python3 -m venv .venv \
    && .venv/bin/pip install -U pip \
    # fake stub module to install deps via pip
    && mkdir -p src/adminui \
    && touch src/adminui/__init__.py \
    && .venv/bin/pip install -e .

ENV STATIC_DIR=/var/www/static
RUN \
    # FontAwesome font
    mkdir -p ${STATIC_DIR} \
    && curl -L -O https://use.fontawesome.com/releases/v7.1.0/fontawesome-free-7.1.0-web.zip \
        && unzip -o fontawesome-free-7.1.0-web.zip -d ${STATIC_DIR}/ \
        && rm -f fontawesome-free-7.1.0-web.zip \
    && curl -L -O https://github.com/twbs/bootstrap/releases/download/v5.3.8/bootstrap-5.3.8-dist.zip \
        && unzip -o bootstrap-5.3.8-dist.zip -d ${STATIC_DIR}/ \
        && rm -f bootstrap-5.3.8-dist.zip \
    && apk del \
    # WARN: this break apk but saves a lot of space
    # it's OK on prod but comment it during dev if you need packages
    && apk del apk-tools ca-certificates-bundle

ENV ADMIN_USERNAME=
ENV ADMIN_PASSWORD=
ENV SESSION_COOKIE_NAME=
ENV DEFAULT_SESSION_DURATION_MN=

COPY README.md main.py LICENSE /src/
COPY src /src/src/
RUN \
    ls -lh /src/src/adminui/static/ \
    && mv /src/src/adminui/static/*.js /src/src/adminui/static/branding ${STATIC_DIR}/ \
    && .venv/bin/pip install -e . \
    && rm -rf /root/.cache/pip

EXPOSE 80

HEALTHCHECK --interval=5s --timeout=2s --start-period=5s --start-interval=2s --retries=3 CMD ["curl", "-f", "http://localhost/healthz"]
ENTRYPOINT ["/usr/bin/dumb-init", "--"]
CMD ["/src/.venv/bin/fastapi", "run", "--host", "0.0.0.0", "--port", "80"]

