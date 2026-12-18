# Source: https://docs.maptiler.com/guides/on-prem/server/installation/
<!-- Synced from maptiler-docs MCP (read_page) -->

---
title: "Install MapTiler Server"
description: "How to install and run MapTiler Server on different operating systems"
---

# Install MapTiler Server

This section contains information how to set up and and run [MapTiler Server](https://docs.maptiler.com/guides/on-prem/server/) on various platforms and operating systems.

## System requirements

MapTiler Server has low hardware requirements and can run on virtually any platform. If you want to be sure that everything works smoothly, check the [technical specification](https://docs.maptiler.com/guides/self-hosting/map-server/maptiler-server-technical-specification/) to see if your operating system and CPU architecture are officially supported and tested.

## Quick start

Looking just for basic guidance? Here’s the fast track to a default installation:

1.  [Download the installation package](https://www.maptiler.com/server/download/) and run it.
2.  During installation, you set an **admin password** or get an auto-generated one. Copy it.
3.  Open the admin interface at `http://localhost:3650/admin`.
4.  Use your new admin password to log in.
5.  Proceed to [deploy sample maps](https://docs.maptiler.com/guides/on-prem/server/getting-started/).

If you need more info or want to _customize_ your Server setup, see a detailed guide for your operating system (below).

## Basic installations

These guides help you install MapTiler Server on your personal computer or a minicomputer, either for **trial** purposes or as a **basic production setup**.

-   [Windows](https://docs.maptiler.com/guides/on-prem/server/installation/windows/)
-   [macOS](https://docs.maptiler.com/guides/on-prem/server/installation/macos/)
-   [Linux](https://docs.maptiler.com/guides/on-prem/server/installation/linux/)
-   [Raspberry Pi](https://docs.maptiler.com/guides/on-prem/server/installation/raspberry-pi/)

## Network installations

These guides are intended for a **professional production setup**, virtualized environments, or when serving maps over a local network or the internet.

### Container orchestration

-   [Kubernetes](https://docs.maptiler.com/guides/on-prem/server/installation/kubernetes/)
-   [Docker](https://docs.maptiler.com/guides/on-prem/server/installation/docker/)
-   [Docker Compose](https://docs.maptiler.com/guides/self-hosting/map-server/how-to-run-maptiler-server-using-docker-compose)

### Web servers and HTTPS

-   [Docker with HTTPS](https://docs.maptiler.com/guides/self-hosting/map-server/how-to-install-maptiler-server-via-docker-with-https)
-   [Nginx with HTTPS](https://docs.maptiler.com/guides/self-hosting/map-server/maptiler-server-behind-nginx-with-https)
-   [Apache](https://docs.maptiler.com/guides/self-hosting/map-server/maptiler-server-behind-apache)
-   [IIS (Windows Server) with HTTPS](https://docs.maptiler.com/guides/self-hosting/map-server/https-access-to-maptiler-server-using-windows-server-and-microsoft-iis)
