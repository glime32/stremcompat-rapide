# stremcompat-rapide

Patche un paquet `.wgt` de [StremCompat](https://github.com/Alexesmm/stremcompat-lg-webos) (v4.9.3) pour les télés Samsung sous Tizen à mémoire limitée : `1,49 Mo → 1,35 Mo`. [English version](README.en.md)

## Ce que change `tools/fabriquer.py`

- **Proxy vidéo/seek plus réactif (`service/server/proxy.js`) :** ajoute des agents HTTP/HTTPS en `keepAlive` (8 sockets max, 4 libres) sur `readRange()` et `follow()` ainsi que `setNoDelay(true)` sur la socket de sortie — évite une nouvelle poignée de main TLS à chaque avance rapide ou sondage MKV.
- **0 Mo de RAM une fois fermé :** passe `background-support="disable"` dans `config.xml` et réduit l'arrêt automatique du serveur Node de 90 s à 30 s d'inactivité.
- **Interface allégée par défaut :** met `uiLook` sur `light` et `discoverMax` sur `80` (toujours modifiables dans les réglages).
- **Nettoyage :** retire 8 langues serveur inutilisées (`fr.json` gardé) et `-96 Ko` de commentaires dans `service/*.js` (chaque fichier vérifié par `node --check`).

## Utilisation

**Télécharger :** [dernière version](https://github.com/glime32/stremcompat-rapide/releases/latest), prêt à servir.

```sh
python3 tools/fabriquer.py StremCompat-v4.9.3-Samsung.wgt -o construit/StremCompat-opti.wgt
python3 tools/essais.py construit/StremCompat-opti.wgt
aerotizen --tv 192.168.1.X install construit/StremCompat-opti.wgt
```

L'ensemble des scripts pour toute la télé est regroupé dans [tele-samsung-opti](https://github.com/glime32/tele-samsung-opti). MIT pour ces scripts ; StremCompat reste sous sa licence d'origine et n'est pas redistribué ici.
