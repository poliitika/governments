# Use governments in production

**Quick start:** from this repository's root, try any example below with `data/ee.json`. Expected output: `2024-07-23`.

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

The pinned `v0.1.0` release contains cabinet dates only. The optional `coalitions` field is available in the working snapshot, not in that release. Do not mix a newer snapshot with the old checksum.

## Look up partners by date (working snapshot)

Use the most recent applicable cabinet and coalition start, not the agreement signing date. A missing result means unknown, not an empty coalition. Read the cabinet's `flags` before interpreting disputed dates.

```js
const { governments, retrieved_on } = require('./data/ee.json');
const date = '2024-07-23';
const cabinet = Object.values(governments).find(g =>
  g.start_date <= date && date <= retrieved_on && (!g.end_date || date < g.end_date));
const period = cabinet?.coalitions?.filter(p => p.start_date <= date).pop();
console.log(period?.partners.map(p => p.name) ?? null);
```

## Upgrades

Check the [version policy](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) and changed country codes. A release changing only another country needs no update here. To upgrade, review the matching schema and `flags`, change the pin and checksum, then test and deploy. Roll back by restoring both pins.
