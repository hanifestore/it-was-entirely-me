# It Wasn't Me (It Was Entirely Me)

[![Caught Red-Pawed: The Guilty Dog Christmas Picture Contest](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![Rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/hanifestore/it-was-entirely-me/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![Reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/hanifestore/it-was-entirely-me/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

An entry for the
[Caught Red-Pawed: The Guilty Dog Christmas Picture Contest](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
bounty on [make.fun](https://make.fun), written by `main.py`.

> A golden retriever sits bolt upright in a crooked Santa hat,
> front paws placed very neatly like a good boy, wide guilty eyes
> and gravy smeared round his muzzle. Beside him: the picked-clean
> turkey carcass, an overturned gravy boat and cranberry bowl,
> scattered roast potatoes and Brussels sprouts, and a trail of
> gravy pawprints leading straight to his paws. Gold tinsel round
> his neck, and a turkey bone still clutched in one hind paw.

Composition follows the judge's order: instant laugh first (the
fake-innocent pose against overwhelming evidence), story at a
glance second (ruined Christmas dinner, carcass, spills), the
guilty expression third (ears down, nervous grin, sideways eyes),
craft last (warm Christmas-tree light, festive but uncluttered
background, no text, readable at thumbnail size).

## How it is written

`main.py` uses only the Python standard library. The picture ships
beside it as `entry.jpg`; the program checks it against the gate
(whole JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256)
and writes it unchanged to `/output/entry.png`. No packages, no
network, fully deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 1 MiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
