#!/usr/bin/env bash
# Prépare le site publié sur pro.mypharmaia.com (dépôt Victorlabgit/mypharma-pro, GitHub Pages, branche main, racine).
# Usage : bash pro/deploy.sh <dossier du clone de mypharma-pro>
set -euo pipefail
CIBLE="${1:?dossier du clone mypharma-pro}"
ICI="$(cd "$(dirname "$0")" && pwd)"
python3 "$ICI/build_pro.py"
find "$CIBLE" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r "$ICI/index.html" "$ICI/style.css" "$ICI/partage.jpg" "$ICI/merci.html" "$ICI/consent-ga.js" "$ICI/mypharma-pro.js" "$ICI/officine" "$ICI/pharmacies" "$ICI/demo" "$ICI/essayer" "$CIBLE/"
echo "pro.mypharmaia.com" > "$CIBLE/CNAME"
touch "$CIBLE/.nojekyll"
printf 'User-agent: *\nDisallow: /officine/\nDisallow: /demo/\nDisallow: /pharmacies/\n' > "$CIBLE/robots.txt"
printf '# pro.mypharmaia.com\n\nSite publié de My Pharma IA Pro. **Ne pas modifier ici** : la source est `pro/` dans Victorlabgit/mypharma (branche pro), publiée avec `bash pro/deploy.sh`.\n' > "$CIBLE/README.md"
echo "OK : $CIBLE prêt à pousser"
