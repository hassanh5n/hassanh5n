# How I drew the profile

[badges.pxs](./badges.pxs) draws eight 32 × 32 tiles in a single PixelScript canvas. The compiler writes a PPM. [badges.py](./badges.py) converts the black background to transparency and scales the result with nearest-neighbor sampling.

[world.py](./world.py) draws the map tiles, six party sprites, bitmap letters and animation frames. Each character key represents a palette entry. The night map swaps colors and lights the lab windows. Both dialogue boxes use the [transparent portrait](../assets/hassan.png) adapted from my avatar.

The trainer log follows four routes from the forest to the mountain pass. The route banners reuse the party sprites, and the skill lists live in the profile README so you can edit them without redrawing the maps.

## Rebuild locally

Use Python 3.10 or newer and Pillow. Run these commands from the profile repository root. The compiler checkout belongs beside this repository.

```sh
python -m pip install Pillow
git clone https://github.com/hassanh5n/Pixel-Script.git ../Pixel-Script
git -C ../Pixel-Script checkout 202a6776fbefa51e8ce636a91833b28f5e8bb81a
python art/badges.py ../Pixel-Script
python art/world.py
```

If you already have PixelScript, pass its path to the badge script and skip cloning. Both scripts only write local artwork. The animations loop in the browser without any scheduled jobs.
