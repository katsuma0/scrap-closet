# Demo closet

`closet.json` is the closet the web app opens on when it is published on the web (GitHub Pages, at katsuma.ca/scrap-closet or the github.io address), the first time someone visits with an empty closet. Visitors can look around, mix outfits and open the looks; their changes stay in their own browser. A note above the closet says it is a demo, with *Start my own* (an empty closet) and *Got it*. Clear everything in More also starts an empty closet, and the demo does not come back.

On a computer the app is being worked on (localhost or a home network address) the demo is not loaded, unless the address ends in `?demo` (e.g. `http://localhost:8080/?demo`). The iPhone app never has it: this folder is not copied into the app, and the app always starts with the user's own closet.

## The file

It is a backup from the app (More → Backup), slimmed for the web: the original photos, cut-out settings and prices are taken out, and the stickers are recompressed (WebP, at most 560 px), so about 96 MB became about 8.5 MB (about 6.6 MB as GitHub Pages sends it).

## Updating it

1. In the app: More → Backup, and get the file onto the Mac.
2. Slim it and put it here (needs Python 3 with Pillow: `pip3 install pillow`):

   ```
   cd ~/github/scrap-closet
   python3 demo/slim.py ~/Downloads/my-closet-YYYY-MM-DD.json demo/closet.json
   git add demo/closet.json
   git commit -m "Update the demo closet"
   git push
   ```

Everything in the file is public on the Pages site: stickers, names, brands, notes and wear counts.
