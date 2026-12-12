# Academic website — Hugo V1

Install Hugo (recommended 0.145.0) on Ubuntu. From this directory run `hugo server` and open http://localhost:1313. Build with `hugo --minify`.

Create a public GitHub repository named `deckyal.github.io` (assuming your username is deckyal). Copy all files including hidden `.github` and `.gitignore` into the repository. Push to main. In Settings > Pages > Build and deployment choose GitHub Actions. Run the workflow if necessary. Change baseURL in hugo.toml if your address differs.

Edit content/*.md and content/posts/*.md; navigation is in data/navigation.json, CSS in static/css/site.css. No third-party theme required. The imported content uses Markdown with embedded HTML to preserve lists and links. Review source spelling and dates before publishing. The profile image is the supplied WebP. The embedded Google map was replaced by a link. Default WordPress sample/privacy pages and empty navigation containers were omitted; news listing was rebuilt. No WordPress admin metadata is included. Hugo was not installed in the creation environment, so build and browser testing remain to be done locally. External links were not checked.
