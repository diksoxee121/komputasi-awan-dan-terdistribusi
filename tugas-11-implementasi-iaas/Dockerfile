FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y curl python3 procps && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

COPY provision.sh .
RUN sed -i 's/\r$//' provision.sh && chmod +x provision.sh

ENTRYPOINT ["bash", "./provision.sh"]