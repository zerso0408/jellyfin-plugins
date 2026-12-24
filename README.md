# Jellyfin-Plugins

Ein Plugin-Repository für **Jellyfin 12.0** mit allen Plugins von zerso0408.

## Einrichten

In Jellyfin unter Dashboard → Plugins → Repositories verwalten diese Adresse eintragen:

```
https://raw.githubusercontent.com/zerso0408/jellyfin-plugins/main/manifest.json
```

| Plugin | Was es macht |
|---|---|
| [JellyMax Stats](https://github.com/zerso0408/jellyfin-plugin-jellymax-stats) | Der eigene Wiedergabeverlauf jedes Nutzers für die JellyMax-App |
| [Push Notifications](https://github.com/zerso0408/jellyfin-plugin-push-notifications) | Nachrichten über neue Folgen und verfügbare Seerr-Anfragen |
| [Home Sections Plus](https://github.com/zerso0408/jellyfin-plugin-home-sections-plus) | Zusätzliche Sections für Home Screen Sections |
| [Server Defaults](https://github.com/zerso0408/jellyfin-plugin-server-defaults) | Serverweite Bibliotheksreihenfolge |
| [Home Screen Sections](https://github.com/zerso0408/jellyfin-plugin-home-sections) | Fork von [IAmParadox27](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) |
| [JellyMax Core](https://github.com/zerso0408/jellyfin-plugin-jellymax-core) | Fork von [Streamyfin](https://github.com/streamyfin/jellyfin-plugin-streamyfin) für die JellyMax-App |
| [Watchlist](https://github.com/zerso0408/jellyfin-plugin-watchlist) | Watchlist-Seite in der Weboberfläche, abgeglichen mit Seerr (ersetzt die KefinTweaks-Watchlist) |

## Wie es funktioniert

Jedes Plugin hat ein eigenes Repo mit eigenen Releases und eigener `manifest.json`. Stündlich fügt
GitHub Actions sie hier zu einer zusammen. Sofort geht es unter Actions → Merge manifests → Run workflow.

Ein neues Plugin kommt dazu, indem man sein Repo in `repos.json` einträgt.
