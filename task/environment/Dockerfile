FROM ubuntu:24.04@sha256:8a5f361301ec4e3d93707293a90623aef5c5896a2bf75330386ab9790ae6ae04

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pip \
    python3-pytest \
    mdadm \
    lvm2 \
    e2fsprogs \
    util-linux \
    coreutils \
    jq \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --break-system-packages pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY setup_storage.sh /usr/local/bin/setup_storage.sh
RUN chmod +x /usr/local/bin/setup_storage.sh
