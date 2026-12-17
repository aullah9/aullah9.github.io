# Aleem Ullah — personal website

Hugo 0.147.9; original XMin theme by Yihui Xie, vendored without modifications from commit 965cab9b76d43aceda834831a6e7e87efb973278. See themes/hugo-xmin/LICENSE.md (MIT). Site-specific templates and CSS are separate from the theme.

## Preview locally

Install Hugo 0.147.9 or newer (https://gohugo.io/installation/). In this directory:

    hugo server

Open http://localhost:1313/. For a static build, run:

    hugo --minify
    python3 tests/check_site.py public
    python3 -m http.server 8000 --directory public

## Add a technical blog post

    hugo new content blog/my-first-post.md

Edit the Markdown under content/blog/. Set draft: false only when ready. For math, set math: true in the front matter. Inline math uses \( E = Mc^2 \); display math uses $$ ... $$ or \[ ... \]. Python fences start with three backticks followed by python and end with three backticks. MathJax loads from jsDelivr only on math-enabled pages. Hugo renders syntax highlighting during the build.

## Deploy on GitHub Pages

The included workflow builds and tests the website, then deploys from main. In GitHub repository Settings → Pages → Build and deployment, choose GitHub Actions. The base URL is preconfigured for https://aullah9.github.io/. Push or merge the project into main, and check the Actions run.

The blog has no published articles. Contact links and profile photo were sourced from the old site; education, role and qualifications were updated using the user's previously provided history. Confirm the CV, contact links, and licensure status before public release. No former template-author content is included in the rendered site.

## Temporary branch-based publishing fallback

The generated static site is also committed at the repository root with a .nojekyll marker, because GitHub Pages currently uses main / (root). After editing content, build with Hugo and synchronize public/ to the matching root output paths. Once Pages settings can be switched to GitHub Actions, the workflow will publish fresh output automatically. Do not remove the Hugo source directories.
