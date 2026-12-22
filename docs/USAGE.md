# Use governments in production

**Quick start:** from this repository's root, try one of the three language examples with `data/ee.json` to print `2024-07-23`.

## Pin a country snapshot

Use one [release](https://github.com/poliitika/governments/releases) per repository, not per country. Download the `ee.json` asset during your Linux build. Pin the version and the reviewed digest from `SHA256SUMS` together in your app. Never use `main` or `latest` in a production build.

```sh
set -eu
version=v0.1.0
sha256=b11df32310d405fee65e3095c30b4d51f687283f0ce9ccf6ed5bf4e9006af80e
url="https://github.com/poliitika/governments/releases/download/$version/ee.json"
mkdir -p data
tmp=$(mktemp data/ee.json.XXXXXX)
trap 'rm -f "$tmp"' EXIT
curl -fsSL --max-time 60 "$url" -o "$tmp"
printf '%s  %s\n' "$sha256" "$tmp" | sha256sum -c -
chmod 644 "$tmp"
mv "$tmp" data/ee.json
```

Check the terms of the pinned version before redistribution. Ship the verified file and its required license and attribution notices with the application. Read it locally from the app root:

### PHP 7.3+

```php
<?php
$data = json_decode(file_get_contents('data/ee.json'), true, 512, JSON_THROW_ON_ERROR);
echo $data['governments']['ee:government:54']['start_date'], PHP_EOL;
```

### JavaScript (Node.js, CommonJS)

```js
const data = require('./data/ee.json');
console.log(data.governments['ee:government:54'].start_date);
```

### Python 3

```python
import json
from pathlib import Path

data = json.loads(Path('data/ee.json').read_text(encoding='utf-8'))
print(data['governments']['ee:government:54']['start_date'])
```

The pinned `v0.1.0` release contains cabinet dates only. The optional `coalitions` and `in_exile` fields are available in the working snapshot. Do not mix a newer snapshot with the old checksum.

## Look up partners by date (working snapshot)

The domestic lookup skips records with `in_exile: true`. Older rows without `in_exile` remain eligible. It includes the cabinet's start and `retrieved_on` and excludes a recorded cabinet end date. Within the cabinet, it uses the latest coalition period that starts on or before the requested date. A `null` result means the snapshot has no verified domestic partner data for that date. Read the cabinet's `flags` before interpreting disputed dates.

```js
const { governments, retrieved_on } = require('./data/ee.json');
const date = '1992-06-01';
const cabinet = Object.values(governments).find(g =>
  g.in_exile !== true && g.start_date <= date && date <= retrieved_on &&
  (!g.end_date || date < g.end_date));
const period = cabinet?.coalitions?.filter(p => p.start_date <= date).pop();
console.log(period?.partners.map(p => p.name) ?? null);
```

The example returns `['Rahvarinne', 'Koonderakond']` for cabinet 35 during its overlap with cabinet 33.

## Upgrades

Check the [version policy](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) and changed country codes. A release changing only another country needs no update here. To upgrade, review the matching schema and `flags`, change the pin and checksum, then test and deploy. Roll back by restoring both pins.
