# Dike Kingsley — Portfolio

A static site: open `index.html` in any browser, no build tools needed.

## Change the content
1. Edit the lists at the top of `build.py` (projects, experience, skills).
2. Run `python3 build.py`. It rewrites `index.html` from `template.html`.

- To hide the "Visit live site" button while a site is down, set `live=False` on that project.
- Thumbnails live in `assets/work/<slug>.jpg`, and hover previews in `assets/work/<slug>.mp4`.
- Your CV download is `assets/Dike-Kingsley-Resume.pdf`. Replace that file to update it.

## Preview locally
    python3 -m http.server 8123
then open http://127.0.0.1:8123

## Publish
Upload the whole folder (everything except build.py, template.html and README.md is needed) to any static host:
GitHub Pages, Netlify, Cloudflare Pages, or an Nginx server.
