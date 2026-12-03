# Self-hosting the stack

Umami, Uptime Kuma and Listmonk on one VPS, with automatic HTTPS.

**Cost:** a VPS with 2 GB of RAM at around €4–6 a month (Hetzner, OVH, Netcup, Contabo...). For GDPR, pick an EU data center.
**Time:** 30–45 minutes the first time.

## 1. Prepare the server

On a fresh Ubuntu or Debian:

```bash
# updates and firewall
sudo apt update && sudo apt upgrade -y
sudo ufw allow OpenSSH && sudo ufw allow 80 && sudo ufw allow 443 && sudo ufw enable

# Docker
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER   # then log out and back in
```

## 2. Point the subdomains at the server

In Cloudflare → DNS, add three **A** records pointing to the VPS IP, **with the grey cloud** (DNS only), so Caddy can get certificates:

| Name | Type | Value |
|---|---|---|
| `stats` | A | VPS IP |
| `status` | A | VPS IP |
| `news` | A | VPS IP |

## 3. Start

```bash
git clone https://github.com/YOUR-USER/launch-kit.git
cd launch-kit/self-host
cp .env.example .env
nano .env            # fill in domains and passwords (openssl rand -hex 32)
docker compose up -d
docker compose logs -f caddy   # wait for "certificate obtained successfully"
```

## 4. First login

| Service | URL | Initial credentials |
|---|---|---|
| Umami | `https://stats.yourdomain.com` | `admin` / `umami`: **change it immediately** |
| Uptime Kuma | `https://status.yourdomain.com` | on first visit pick the database (**SQLite** is fine), then create the user |
| Listmonk | `https://news.yourdomain.com/admin` | the ones in `.env` |

In Listmonk go to **Settings → SMTP** and add an SMTP (Brevo or Resend, for example), or it can't send.

## Backups

Data lives in Docker volumes. A minimal daily database backup for a cron job:

```bash
docker compose exec -T umami-db pg_dump -U umami umami | gzip > umami-$(date +%F).sql.gz
docker compose exec -T listmonk-db pg_dump -U listmonk listmonk | gzip > listmonk-$(date +%F).sql.gz
```

Copy the files off the server, for example to Cloudflare R2. A backup that only lives on the same server isn't a backup.

## Updating

```bash
docker compose pull && docker compose up -d
```

## A note on Uptime Kuma

If this server also hosts your site, Uptime Kuma can't warn you when the server dies. In that case also use a free external monitor (UptimeRobot or Better Stack) that checks both your site **and** `status.yourdomain.com`.
