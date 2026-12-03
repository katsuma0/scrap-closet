# Demo closet

The web app on GitHub Pages will open on this closet as a demo, so visitors can look around without adding anything themselves. The iPhone app is not affected: it never copies this folder and always starts with the user's own, empty closet.

## Adding the closet

1. In the app (on the iPhone): **More → Backup**, and save the file (AirDrop it to the Mac, or save it to iCloud Drive).
2. Put it in this folder with exactly this name:

   ```
   demo/closet.json
   ```

3. Push it from the Mac. GitHub's website only takes files up to 25 MB, so use git rather than uploading in the browser:

   ```
   cd ~/my-closet
   git checkout main
   git pull
   cp ~/Downloads/my-closet-*.json demo/closet.json
   git add demo/closet.json
   git commit -m "Demo closet"
   git push
   ```

   GitHub refuses single files over 100 MB, and warns over 50 MB. If the push is refused, say so: the backup can be made smaller (see below).

## Before it goes public

- **Everything in the file becomes public** on the Pages site: photos of the clothes (including the original photos, which can show the room around them), names, brands, notes, prices and wear counts. Remove anything you would not want strangers to see before taking the backup, or ask for it to be stripped from the file.
- **Size:** every visitor downloads this file when the demo opens. A full backup with original photos can be around 100 MB, which is slow on a phone. The demo only needs the cut-out stickers, so the file will be slimmed down (original photos and prices dropped, pictures recompressed) to a few MB before the demo uses it.
