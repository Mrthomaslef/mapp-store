#!/usr/bin/env python3
"""Publie (ou met à jour / retire) une app de Marie sur le Mapp Store.

Écrit dans apps-marie.json puis fait git commit + push (sauf --no-push).
Exemples :
  python3 scripts/publier_app_marie.py --url https://marie.github.io/mon-app/ \
      --title "Mon App" --subtitle "Ce qu'elle fait" --emoji 🧸 --category pediatrie-clinique
  python3 scripts/publier_app_marie.py --retirer mon-app
"""
from __future__ import annotations
import argparse, datetime, json, re, subprocess, sys, unicodedata
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "apps-marie.json"
CATEGORIES = {"pediatrie-clinique", "famille-quotidien", "emile-loisirs"}


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "app"


def https_url(u: str, label: str) -> str:
    p = urlparse(u or "")
    if p.scheme != "https" or not p.netloc:
        sys.exit(f"❌ {label} doit être une adresse https:// valide : {u!r}")
    return u


def git(*args: str) -> None:
    subprocess.run(["git", "-C", str(ROOT), *args], check=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", help="Adresse en ligne de l'app (https://…)")
    ap.add_argument("--title", help="Nom affiché")
    ap.add_argument("--subtitle", default="", help="Phrase courte de description")
    ap.add_argument("--emoji", default="💖")
    ap.add_argument("--category", default="famille-quotidien", choices=sorted(CATEGORIES))
    ap.add_argument("--logo", default="", help="URL https du logo (sinon apple-touch-icon.png de l'app)")
    ap.add_argument("--github", default="", help="URL du dépôt GitHub de l'app")
    ap.add_argument("--id", default="", help="Identifiant (par défaut : dérivé du nom)")
    ap.add_argument("--retirer", metavar="ID", help="Retire l'app portant cet identifiant")
    ap.add_argument("--no-push", action="store_true")
    a = ap.parse_args()

    apps = json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else []

    if a.retirer:
        before = len(apps)
        apps = [x for x in apps if x["id"] != a.retirer]
        if len(apps) == before:
            sys.exit(f"❌ Aucune app « {a.retirer} » (ids : {', '.join(x['id'] for x in apps) or 'aucun'})")
        msg = f"Mapp Store : retrait de {a.retirer}"
    else:
        if not a.url or not a.title:
            sys.exit("❌ --url et --title sont obligatoires")
        url = https_url(a.url, "--url")
        if not url.endswith("/") and not urlparse(url).path.rsplit("/", 1)[-1].count("."):
            url += "/"
        entry = {
            "id": "marie-" + slugify(a.id or a.title).removeprefix("marie-"),
            "title": a.title.strip()[:60],
            "subtitle": a.subtitle.strip()[:140],
            "category": a.category,
            "emoji": a.emoji.strip()[:4] or "💖",
            "logoUrl": https_url(a.logo, "--logo") if a.logo else url.rstrip("/") + "/apple-touch-icon.png",
            "prodUrl": url,
            "githubUrl": https_url(a.github, "--github") if a.github else "",
            "updatedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        apps = [x for x in apps if x["id"] != entry["id"]] + [entry]
        msg = f"Mapp Store : publication de {entry['title']}"

    FILE.write_text(json.dumps(apps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"✅ apps-marie.json : {len(apps)} app(s) de Marie")
    if a.no_push:
        return
    git("pull", "--rebase", "--autostash", "-q")
    git("add", "apps-marie.json")
    git("commit", "-q", "-m", msg)
    git("push", "-q")
    print("🚀 En ligne d'ici ~1 min : https://mrthomaslef.github.io/mapp-store/ (tirer pour rafraîchir)")


if __name__ == "__main__":
    main()
