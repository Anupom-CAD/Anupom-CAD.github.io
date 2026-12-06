# Anupom-CAD.github.io

Design portfolio of A R M Nazmul Ahsan Anupom, in English and German.

**Live site:** https://anupom-cad.github.io

To view it on your computer, download this repository and double-click `index.html` (open it from the extracted folder, not from inside a zip).

## What is in it

- `index.html`: the home page (cover, at a glance, projects, skills, experience, contact). German: `de/index.html`.
- `projects/`: one page per project (10). German: `de/projects/`.
- `cv/`: your CVs. The English site links the English CV, the German site the German one.
- `img/`: all pictures. Logos and company names have been removed from them.
- `privacy.html` and `de/datenschutz.html`: the privacy pages.

## Still to do

- [ ] German: have a native speaker read it.
- [ ] Legal: the privacy page is a simple draft, not legal advice. Check if you need an Impressum.

## Change the text

All the text is in one file: `build.py`. English and German sit side by side, like this:

    ("Outdoor unit", "Außengerät")

1. Install Python from python.org if you do not have it.
2. Open `build.py` in a text editor, for example Notepad or VS Code.
3. Change the text inside the quotes. Change both languages, and keep the quotes and commas.
4. Save the file.
5. Open a terminal in this folder and run:

       python build.py

6. Double-click `index.html` to check the result.

Do not edit the HTML files directly, because `build.py` overwrites them.

If you see an error after step 5, you probably removed a quote or comma. Undo your last change and try again.

## Change or add pictures

- **Replace a picture:** give the new file the same name and type in the `img` folder, and keep a similar shape.
- **Add a project:** copy one project block in the `PROJECTS` list in `build.py`, then change its `id`, text and pictures. New pictures must also be listed in `imgsizes.json` as type, width, height. In `tags`, use `design`, `sim`, `prod` or `solve` to choose which skills it proves.
- **Replace a CV:** put the new PDF in `cv/` with the same file name.

After changing `site.css` or `site.js`, raise the `VERSION` number at the top of `build.py` (from "5" to "6", and so on) and run it again, so visitors do not get an old saved copy.

## Update the live site

The site is published with GitHub Pages from the `main` branch of this repository. Any change pushed or uploaded to `main` goes live within a few minutes.

1. Change the files on your computer (usually `build.py`, then run `python build.py`).
2. On GitHub, open this repository, choose "Add file" then "Upload files", and upload the changed files into the same folders. Or push them with git.
3. Wait a few minutes and reload https://anupom-cad.github.io

**Note:** keep the `.nojekyll` file in the repository. It tells GitHub to serve the files exactly as they are.
