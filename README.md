# Списки для OpenWrt / Podkop

Репозиторий содержит защищённые резервные копии списков рабочего роутера,
отдельные подборки для OpenCode и Claude и исторические списки GeoSite.

## Актуальные резервные копии

Основной каталог для восстановления списка — [mirrors/accepted](mirrors/accepted/).
Начальный снимок получен из рабочего кэша Podkop 23 декабря 2026 года после
переноса Хабра в Direct. Он охватывает 62 внешних списка маршрутизации,
два дополнительных SNI-источника и шесть публичных ручных списков.

| Секция Podkop | Назначение | Внешние | Ручные |
| --- | --- | ---: | ---: |
| [ADS Block](mirrors/README.md#ads-block) | Блокировка рекламы | 1 | 0 |
| [Twitch chat direct](mirrors/README.md#twitch-chat-direct) | Чат Twitch напрямую | 0 | 1 |
| [Proxy exceptions](mirrors/README.md#proxy-exceptions) | Приоритетные исключения через VPN | 3 | 1 |
| [Direct](mirrors/README.md#direct) | Российские сервисы и согласованные прямые исключения | 25 | 2 |
| [main](mirrors/README.md#main) | Основной набор проксирования | 33 | 2 |
| [SNI](mirrors/README.md#sni) | Дополнительные списки маскировки | 2 | 0 |
| **Всего** | | **64** | **6** |

[Полный каталог с оригиналами и прямыми Raw-ссылками для всех 70 списков](mirrors/README.md#каталог-списков).

### Как выбрать файл

- Для восстановления внешнего списка откройте нужную секцию в каталоге и
  скопируйте ссылку **Raw** из строки соответствующего оригинала.
- Доменные списки и списки IP/подсетей добавляются в соответствующие поля
  Podkop. Для наборов сообщества SRS проверьте, как используются доменные и
  IP-условия в вашей версии Podkop.
- Ручные списки находятся в [mirrors/manual](mirrors/manual/) и предназначены
  для переноса в поля ручного ввода. Два частных инфраструктурных домена
  Direct доступны владельцу в отдельном зашифрованном бэкапе настроек.

Зеркала подготовлены для резервного восстановления. В конфигурации роутера
на момент снимка использовались ссылки на оригинальные проекты.

### Как защищены зеркала

| Где искать | Что хранится |
| --- | --- |
| [accepted](mirrors/accepted/) | Последние принятые рабочие версии |
| [pending](mirrors/pending/) | Кандидаты, которые требуют проверки |
| [review.json](mirrors/review.json) | Добавления, удаления, изменения структуры, ошибки и SHA-256 кандидатов |
| [sources.json](mirrors/sources.json) | Исходные URL, формат, путь и контрольная сумма исходного файла |
| [manual](mirrors/manual/) | Публичные части ручных правил роутера |

Ежедневный [Guarded list mirrors](https://github.com/cfyz1297/podkop-lists/actions/workflows/guarded-mirrors.yml)
запускается в 05:43 UTC (08:43 МСК). Он сравнивает содержимое всех 64 внешних
источников. Форматные изменения при совпадении условий применяются автоматически.
Любое изменение состава отправляется в pending. При ошибке загрузки или
некорректном содержимом сохраняется рабочая версия. Проверка нового домена
на принадлежность сервису требует анализа владельцем.

[Подробная инструкция обновления и принятия изменений](mirrors/README.md#автоматическое-обновление).

## Отдельные подборки для сервисов

### OpenCode Zen / Go

Добавьте одну ссылку в поле **Внешние списки доменов** нужной секции Podkop:

- [Расширенный список — рекомендуемый](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/opencode/opencode-zen-go-extended-domains.txt)
- [Минимальный список](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/opencode/opencode-zen-go-domains.txt)

[Состав, источники и инструкция](opencode/README.md).

### Claude / Anthropic

Домены — в поле **Внешние списки доменов**, подсети — в поле **Внешние списки
подсетей** нужной секции Podkop:

- [Расширенный список доменов — рекомендуемый](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/claude/claude-extended-domains.txt)
- [Минимальный список доменов](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/claude/claude-domains.txt)
- [CDN артефактов — опционально](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/claude/claude-artifacts-cdn-domains.txt)
- [Подсети Anthropic](https://raw.githubusercontent.com/cfyz1297/podkop-lists/main/claude/claude-ipv4-anthropic.txt)

[Состав, источники и инструкция](claude/README.md).

## Исторические списки GeoSite

Снимки первоначальных 26 восстановленных списков из кэша Podkop от
23.12.2026 (3 273 записи). В этих каталогах сохранены исходные SRS и
читаемые JSON с условиями совпадения доменов, суффиксов и регулярных выражений.

- [Direct](direct/README.md) — 22 списка прямой маршрутизации.
- [Proxy exceptions](proxy-exceptions/README.md) — Google, Telegram и Twitch.
- [ADS Block](ads-block/README.md) — блокировка рекламы.

Для резервирования актуальной конфигурации используйте каталог mirrors.

## Автоматизации

| Workflow | Запуск (UTC / МСК) | Назначение |
| --- | --- | --- |
| [Guarded list mirrors](https://github.com/cfyz1297/podkop-lists/actions/workflows/guarded-mirrors.yml) | 05:43 / 08:43 | Защищённые зеркала 64 текущих внешних источников, проверка кандидатов |
| [update-lists](https://github.com/cfyz1297/podkop-lists/actions/workflows/update-lists.yml) | 04:17 / 07:17 | Независимое обновление специализированных подборок Claude/Anthropic |

В update-lists файл claude-extended-domains.txt приводится к объединению
публичных GeoSite [MetaCubeX](https://github.com/MetaCubeX/meta-rules-dat)
и [v2fly](https://github.com/v2fly/domain-list-community), а
claude-ipv4-anthropic.txt пересобирается из RIPE Stat по AS399358.
В этих двух специализированных файлах состав может уменьшаться при
изменениях оригиналов. Защищённые зеркала проверяются отдельным workflow
и сохраняют последнюю принятую версию.

Минимальный и CDN-список Claude, а также исходные файлы OpenCode остаются
ручными. Диагностические IPv4-снимки в этих папках следует использовать с
учётом их назначения.

Локальные тесты:

```sh
node --test
python3 -m unittest scripts.test_mirror_lists
```
