# Gumroad Covers

Upload these on each product's edit page in Gumroad.

| Product | Cover images (1280×720, upload in this order) | Thumbnail (600×600) |
|---|---|---|
| AI Side Hustle Starter Kit (FREE) · https://pusoetsile.gumroad.com/l/xfchjo | `starter-kit-cover-1.png`, `starter-kit-cover-2.png` | `starter-kit-thumbnail.png` |
| The Hustle Scorecard (FREE) · https://pusoetsile.gumroad.com/l/vyzyez | `hustle-scorecard-cover-1.png`, `hustle-scorecard-cover-2.png` | `hustle-scorecard-thumbnail.png` |

Rebuild after changing a product PDF: re-export the page images into `assets/` with `pdftoppm`,
then `python3 build_covers.py && node render.js` (the HTML files are intermediate and can be deleted).
