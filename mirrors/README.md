# Резервные копии активных списков Podkop

Снимок маршрутизации от 23.12.2026 после переноса Habr в Direct. Выгружены
62 внешних файла из рабочего кэша, 2 дополнительных публичных SNI-списка,
а также 6 обезличенных ручных списков. Два частных инфраструктурных домена
Direct остаются в зашифрованном бэкапе роутера, доступном владельцу.

## Структура каталога

- [accepted/](accepted/) — рабочие копии с последней принятой версией.
- [pending/](pending/) — новые версии оригиналов на проверку.
- [review.json](review.json) — полные добавления, удаления, изменения
  структуры правил, SHA-256 кандидатов и ошибки исходных источников.
- [sources.json](sources.json) — точные исходные URL, формат, путь, исходный
  SHA-256, число элементов и происхождение исходного снимка.
- [manual/](manual/) — публичные части ручных правил из текущего UCI.
  Их владельцу следует обновлять вручную при изменении конфигурации.

Пути внутри accepted повторяют секции роутера и сохраняют имена upstream-проектов,
чтобы одноимённые списки, например discord или russia_inside, не конфликтовали.
Форматы оригиналов сохранены, включая бинарные SRS, IPv4, IPv6 и текстовые
списки. Исходные источники и авторство указаны в sources.json.

## Каталог списков

Ссылки **Raw** ведут на принятые резервные копии. В столбце «Оригинал» указаны исходные URL, которые использовались в конфигурации. Для SRS сообщества сохраняются все содержащиеся в нём условия. Выбор поля при восстановлении зависит от поддержки формата и типа набора в вашей версии Podkop.

### ADS Block

Блокировка рекламы.

| Список | Поле Podkop | Оригинал | Резервная копия |
| --- | --- | --- | --- |
| `geosite-category-ads-all.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-category-ads-all.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/ads-block/SagerNet/sing-geosite/geosite-category-ads-all.srs) |

### Twitch chat direct

Ручное исключение для чата Twitch.

| Список | Поле Podkop | Оригинал | Резервная копия |
| --- | --- | --- | --- |
| `user_domains_text.txt` | Домены вручную | Снимок UCI | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/manual/twitch-chat-direct/user_domains_text.txt) |

### Proxy exceptions

Приоритетные исключения через VPN.

| Список | Поле Podkop | Оригинал | Резервная копия |
| --- | --- | --- | --- |
| `geosite-twitch.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-twitch.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/proxy-exceptions/SagerNet/sing-geosite/geosite-twitch.srs) |
| `geosite-google.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-google.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/proxy-exceptions/SagerNet/sing-geosite/geosite-google.srs) |
| `geosite-telegram.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-telegram.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/proxy-exceptions/SagerNet/sing-geosite/geosite-telegram.srs) |
| `user_domains_text.txt` | Домены вручную | Снимок UCI | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/manual/proxy-exceptions/user_domains_text.txt) |

### Direct

Российские сервисы, согласованные прямые исключения и CDN игровых платформ.

| Список | Поле Podkop | Оригинал | Резервная копия |
| --- | --- | --- | --- |
| `geosite-category-ru.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-category-ru.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-category-ru.srs) |
| `geosite-zoom.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-zoom.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-zoom.srs) |
| `geosite-reddit.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-reddit.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-reddit.srs) |
| `geosite-tumblr.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-tumblr.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-tumblr.srs) |
| `geosite-pinterest.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-pinterest.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-pinterest.srs) |
| `geosite-duckduckgo.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-duckduckgo.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-duckduckgo.srs) |
| `geosite-yahoo.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-yahoo.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-yahoo.srs) |
| `geosite-oracle.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-oracle.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-oracle.srs) |
| `geosite-blender.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-blender.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-blender.srs) |
| `geosite-debian.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-debian.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-debian.srs) |
| `geosite-canonical.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-canonical.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-canonical.srs) |
| `geosite-python.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-python.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-python.srs) |
| `geosite-doi.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-doi.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-doi.srs) |
| `geosite-springer.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-springer.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-springer.srs) |
| `geosite-elsevier.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-elsevier.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-elsevier.srs) |
| `geosite-sciencedirect.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-sciencedirect.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-sciencedirect.srs) |
| `geosite-sci-hub.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-sci-hub.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-sci-hub.srs) |
| `geosite-duolingo.srs` | Домены (SRS) | [SagerNet/sing-geosite](https://raw.githubusercontent.com/SagerNet/sing-geosite/rule-set/geosite-duolingo.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/SagerNet/sing-geosite/geosite-duolingo.srs) |
| `ru_domains.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/ru_domains.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/Dushnilin/tachyon-lists/ru_domains.srs) |
| `ru_whitelist.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/ru_whitelist.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/Dushnilin/tachyon-lists/ru_whitelist.srs) |
| `steam_cdn.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/steam_cdn.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/Dushnilin/tachyon-lists/steam_cdn.srs) |
| `consoles_cdn.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/consoles_cdn.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/Dushnilin/tachyon-lists/consoles_cdn.srs) |
| `ru-standard.domains.txt` | Домены (TXT/LIST) | [kyoresuas/ru-direct](https://raw.githubusercontent.com/kyoresuas/ru-direct/release/ru-standard.domains.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/kyoresuas/ru-direct/ru-standard.domains.txt) |
| `ru-standard.ipv4.txt` | Подсети (IP) | [kyoresuas/ru-direct](https://raw.githubusercontent.com/kyoresuas/ru-direct/release/ru-standard.ipv4.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/kyoresuas/ru-direct/ru-standard.ipv4.txt) |
| `ru-standard.ipv6.txt` | Подсети (IP) | [kyoresuas/ru-direct](https://raw.githubusercontent.com/kyoresuas/ru-direct/release/ru-standard.ipv6.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/direct/kyoresuas/ru-direct/ru-standard.ipv6.txt) |
| `user_domains_text.txt` | Домены вручную | Снимок UCI | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/manual/direct/user_domains_text.txt) |
| `user_subnets_text.txt` | IP/подсети вручную | Снимок UCI | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/manual/direct/user_subnets_text.txt) |

### main

Основной набор проксирования, включая cdn-only и исключения согласно настройкам роутера.

| Список | Поле Podkop | Оригинал | Резервная копия |
| --- | --- | --- | --- |
| `discord.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/discord.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/discord.srs) |
| `telegram.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/telegram.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/telegram.srs) |
| `cloudflare.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/cloudflare.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/cloudflare.srs) |
| `google_play.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/google_play.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/google_play.srs) |
| `hetzner.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/hetzner.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/hetzner.srs) |
| `ovh.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/ovh.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/ovh.srs) |
| `digitalocean.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/digitalocean.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/digitalocean.srs) |
| `cloudfront.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/cloudfront.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/cloudfront.srs) |
| `russia_inside.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/russia_inside.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/russia_inside.srs) |
| `meta.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/meta.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/meta.srs) |
| `twitter.srs` | Сообщество (SRS) | [itdoginfo/allow-domains](https://github.com/itdoginfo/allow-domains/releases/latest/download/twitter.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/itdoginfo/allow-domains/twitter.srs) |
| `opencode-zen-go-extended-domains.txt` | Домены (TXT/LIST) | [cfyz1297/podkop-lists](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/opencode/opencode-zen-go-extended-domains.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/cfyz1297/podkop-lists/opencode-zen-go-extended-domains.txt) |
| `ru-blocked.list` | Домены (TXT/LIST) | [shvchk/unblock-net](https://raw.githubusercontent.com/shvchk/unblock-net/main/lists/ru-blocked.list) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/shvchk/unblock-net/ru-blocked.list) |
| `discord.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/discord.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/discord.srs) |
| `whatsapp.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/whatsapp.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/whatsapp.srs) |
| `openai.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/openai.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/openai.srs) |
| `apple.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/apple.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/apple.srs) |
| `anthropic.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/anthropic.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/anthropic.srs) |
| `google.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/google.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/google.srs) |
| `twitter.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/twitter.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/twitter.srs) |
| `facebook.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/facebook.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/facebook.srs) |
| `instagram.srs` | Домены (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/geo/geosite/instagram.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/instagram.srs) |
| `messengers.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/messengers.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/Dushnilin/tachyon-lists/messengers.srs) |
| `youtube.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/youtube.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/Dushnilin/tachyon-lists/youtube.srs) |
| `xai.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/xai.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/Dushnilin/tachyon-lists/xai.srs) |
| `twitch.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/twitch.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/Dushnilin/tachyon-lists/twitch.srs) |
| `google_ai.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/google_ai.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/Dushnilin/tachyon-lists/google_ai.srs) |
| `russia_inside.srs` | Домены (SRS) | [Dushnilin/tachyon-lists](https://raw.githubusercontent.com/Dushnilin/tachyon-lists/main/release/sing-box/russia_inside.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/Dushnilin/tachyon-lists/russia_inside.srs) |
| `telegram_plain_ipv4.txt` | Подсети (IP) | [123jjck/cdn-ip-ranges](https://raw.githubusercontent.com/123jjck/cdn-ip-ranges/refs/heads/main/telegram/telegram_plain_ipv4.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/123jjck/cdn-ip-ranges/telegram_plain_ipv4.txt) |
| `discord-voice_plain_ipv4.txt` | Подсети (IP) | [123jjck/cdn-ip-ranges](https://raw.githubusercontent.com/123jjck/cdn-ip-ranges/refs/heads/main/discord-voice/discord-voice_plain_ipv4.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/123jjck/cdn-ip-ranges/discord-voice_plain_ipv4.txt) |
| `opencode-ipv4-snapshot-2026-10-19.txt` | Подсети (IP) | [cfyz1297/podkop-lists](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/opencode/opencode-ipv4-snapshot-2026-10-19.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/cfyz1297/podkop-lists/opencode-ipv4-snapshot-2026-10-19.txt) |
| `cdn-only_singbox_ipv4.srs` | Подсети (SRS) | [123jjck/cdn-ip-ranges](https://raw.githubusercontent.com/123jjck/cdn-ip-ranges/refs/heads/main/cdn-only/cdn-only_singbox_ipv4.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/123jjck/cdn-ip-ranges/cdn-only_singbox_ipv4.srs) |
| `AS399358.srs` | Подсети (SRS) | [MetaCubeX/meta-rules-dat](https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/sing/asn/AS399358.srs) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/main/MetaCubeX/meta-rules-dat/AS399358.srs) |
| `user_domains_text.txt` | Домены вручную | Снимок UCI | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/manual/main/user_domains_text.txt) |
| `user_subnets_text.txt` | IP/подсети вручную | Снимок UCI | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/manual/main/user_subnets_text.txt) |

### SNI

Дополнительные источники маскировки SNI, отдельно от правил маршрутизации.

| Список | Поле Podkop | Оригинал | Резервная копия |
| --- | --- | --- | --- |
| `whitelist_sni.txt` | SNI (TXT) | [Runnin4ik/dpi-detector](https://raw.githubusercontent.com/Runnin4ik/dpi-detector/main/whitelist_sni.txt) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/sni/Runnin4ik/dpi-detector/whitelist_sni.txt) |
| `domains.csv` | SNI (CSV) | [cheburcheck](https://cheburcheck.ru/whitelist/domains.csv) | [Raw](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/mirrors/accepted/sni/cheburcheck/domains.csv) |

## Автоматическое обновление

Workflow [guarded-mirrors](../.github/workflows/guarded-mirrors.yml) запускается
каждый день в 05:43 UTC (08:43 МСК) и вручную через Actions. Он скачивает все 64 источника,
проверяет формат и непустое содержимое, декодирует SRS закреплённой версией
sing-box и сравнивает содержимое с accepted.

- Форматные изменения при совпадении условий автоматически обновляют accepted.
- При изменении содержимого, включая любое добавление, удаление и изменение
  условий совпадения доменов/IP, новый валидный файл сохраняется в pending,
  а accepted остаётся прежним. Отчёт показывает изменения по каждому источнику.
- Ошибка сети, пустой, повреждённый или некорректный файл сохраняет прежнюю
  рабочую копию. Ошибка отображается в отчёте и статусе запуска.
- Синтаксически корректный домен сам по себе не доказывает принадлежность
  сервису. DNS также не устанавливает подлинность. Поэтому все содержательные
  изменения требуют проверки владельцем. Автоматического принятия удалений нет.
- Git сохраняет историю принятых копий и кандидатов.

Для использования резервной копии на роутере выбирайте ссылку Raw из
accepted для нужного источника и поля Podkop. Перед переключением проверьте
правила и приоритеты. Сейчас конфигурация роутера использует прежние ссылки.

## Принятие проверенного изменения

После проверки добавленных и удалённых записей скопируйте путь из ключа отчёта и candidate_sha256
из review.json. В корне клона с установленным sing-box выполните:

```sh
python3 scripts/mirror_lists.py --approve 'direct/owner/repo/file.srs' 'SHA256_КАНДИДАТА'
git add mirrors
git commit -m "chore(mirrors): accept reviewed upstream change"
git push
```

Команда проверяет SHA-256 кандидата, его формат и принадлежность каталогу
источников. Проверки логики: `python3 -m unittest scripts.test_mirror_lists`.
