FROM python:3.14.4-slim-trixie AS python-runtime

FROM hashicorp/terraform:1.14.9 AS terraform-runtime

FROM jenkins/jenkins:lts-jdk21

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        libexpat1 \
        libsqlite3-0 \
        libssl3t64 \
        zlib1g && \
    rm -rf /var/lib/apt/lists/*

COPY --from=python-runtime /usr/local/ /usr/local/

COPY --from=terraform-runtime \
    /bin/terraform /usr/local/bin/terraform

RUN ldconfig && \
    python3 --version && \
    python3 -m pip --version && \
    terraform version

USER jenkins
