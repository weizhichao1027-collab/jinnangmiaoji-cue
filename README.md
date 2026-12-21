# Dictation Notes website

Updated on 2026-12-21 for the released iPhone, iPad and Watch **1.1.7** apps and Mac **1.2.6**. This repository maintains the official product, support, privacy and terms pages in 13 languages.

- [Product](https://weizhichao1027-collab.github.io/jinnangmiaoji-cue/)
- [Support](https://weizhichao1027-collab.github.io/jinnangmiaoji-cue/support.html)
- [Privacy](https://weizhichao1027-collab.github.io/jinnangmiaoji-cue/privacy.html)
- [Terms](https://weizhichao1027-collab.github.io/jinnangmiaoji-cue/terms.html)
- [Mac download](https://apps.apple.com/app/id6783130548?platform=mac) and [iPhone / iPad download](https://apps.apple.com/app/id6783130548?platform=iphone)

## Maintained sources

This is the independent repository `weizhichao1027-collab/jinnangmiaoji-cue`. The product repository ignores `store-site/`. Commit and push the website separately. GitHub Pages publishes `main` from the repository root. Preserve `.nojekyll` for the static output.

| Source | Purpose |
| --- | --- |
| `templates/*.html` | Product, support, privacy and terms layouts |
| `i18n/*.json` | All 13 localized texts and metadata |
| `site-config.json` | Public URLs, released versions, requirements, publisher and date |
| `build-i18n.py` | HTML, JSON-LD, sitemap and source-linked factual references |
| `styles.css`, `site.js` | Responsive layout, RTL, focus and legacy language links |
| `prepare-release-assets.py` | Reproducible conversion of approved promotional PNGs |
| `shots/release-20261114/manifest.json` | Mac webpage images still used by the live 1.2.6 pages, plus the earlier mobile set kept for existing URLs |
| `shots/release-20261126/manifest.json` | iPhone, iPad and Watch images from the previous 1.1.3 pages, kept for existing URLs |
| `shots/release-20261207/manifest.json` | iPhone, iPad and Watch images used by the previous 1.1.6 pages, kept for existing URLs |
| `shots/release-20261220/manifest.json` | iPhone, iPad and Watch images used by the live 1.1.7 pages, built from the approved 1.1.7 store artwork |
| `social-preview.html` | 1200 × 630 sharing-image source, rendered to `og.png` |

Run from this directory with Python 3 and Node.js.

```sh
python3 build-i18n.py
python3 build-i18n.py --check
python3 verify-site.py
python3 test-site-builder.py
node --check site.js
git diff --check
```

The site builder uses Python's standard library. Screenshot preparation additionally requires Pillow. From the complete product workspace, run `python3 prepare-release-assets.py` for the earlier 104-image set, `python3 prepare-release-assets.py --mobile-20261126` for the 1.1.3 images, or `python3 prepare-release-assets.py --mobile-20261207` for the iPhone, iPad and Watch images still shown with 1.1.6. The earlier mobile commands read `docs/designs/store-previews-2026-12-04/`. The 1.1.7 set is built by `python3 build-shots-20261220.py` from `docs/designs/store-previews-2026-12-20/` (3 iPhone, 1 iPad and 1 Watch image per locale). Originals stay in that product archive. Each manifest records relative source paths, dimensions, SHA-256 and output byte counts.

Commit generated HTML, sitemap, factual references and webpage assets with their maintained sources. `--check` compares output without writing. The verifier checks metadata, language alternatives, internal links and anchors, image dimensions, platform facts and FAQ answers against visible text.

## Release content

Current pages cover iPhone, iPad and Watch 1.1.7 and Mac 1.2.6. On iPhone and iPad, reading is smoother: transcript, summary and highlights switch without the bottom navigation jumping, saved dictation recordings can be transcribed again, and the tail of long recordings is no longer lost during transcription. On Mac, the summary is written for that recording, the summary page shows the same text you copy or export, source passages stay expandable, and follow-up adds a short sendable message after the action items. Cancelling the cloud transcription send prompt returns that metered trial use. Clearing recordings or deleting all sessions states what will be deleted, and a sentence edited during recording is not overwritten by an unfinished autosave. Earlier behavior remains: transcription and summary of a saved recording finish the step already in progress after you leave the app, edit the transcript or summary on the open note, export an existing M4A without re-encoding the whole file, and keep search marks on the device.

iPhone, iPad and Mac offer one optional 7-day Pro trial lasting 168 consecutive hours, with no automatic charge. If the same Apple Account already claimed the trial on iPhone, Mac treats that claim as used. Unused counts from the earlier per-use Mac trial remain and are not consumed during the 7 days. A lifetime purchase unlocks Pro. Existing valid purchases and qualifying legacy rights remain recognized. Provider credentials and charges are supplied separately by the user. The current App Store determines local prices. There is no subscription.

Privacy describes on-device transcripts, summaries and highlights, text the user agrees to send for a regenerated summary or a live cue, background completion of a step already in progress, on-device completion notices, the 200 MB cloud-transcription limit, selected review text, Watch copies, Recently Deleted retention, provider consent, Apple Speech, Keychain, system backups and deletion scope. iPhone and iPad ask for location only when a recording or dictation ends, to name an untitled note with that place. The address stays in the note and is not sent to AI. Mac does not ask for location. Purchase restoration restores access. Each device keeps its own library, with Watch-to-paired-iPhone transfer described separately.

## URLs and language behavior

Simplified Chinese keeps the existing root URLs. Other languages use `/en/`, `/zh-Hant/`, `/ja/`, `/ko/`, `/es/`, `/fr/`, `/de/`, `/pt-BR/`, `/ru/`, `/ar/`, `/hi/` and `/id/`. Each has all four pages, totaling 52 static pages. Links and language navigation work without JavaScript. Explicit legacy `?lang=` links redirect to their language path and preserve fragments. Browser language does not trigger a redirect.

Fonts are self-hosted Atkinson Hyperlegible and IBM Plex Mono WOFF2 with licenses in `fonts/`. The F2 ribbon icon and light blue branding continue across all pages. iPhone, iPad and Watch images use the 2026-12-20 store artwork (1.1.7). Mac images remain the set used with 1.2.4. The 1.1.6 and earlier sets stay available for existing URLs. Conversations, AI answers and displayed durations are examples. Earlier screenshot URLs stay available for existing links.

Bump `assetVersion` when shared assets change and keep `404.html` in sync. To render `og.png`, open `social-preview.html` at 1200 × 630 and capture the viewport after fonts and images load.

For browser QA, serve this checkout at the actual project path `/jinnangmiaoji-cue/`, using a temporary parent directory with a matching symlink. Check 375/768/1440px, Arabic RTL, keyboard focus, language switching, old query links and a JavaScript-disabled page.

## SEO and factual retrieval

Each page has a localized title and description, self-canonical, 13 reciprocal `hreflang` alternatives and `x-default`, social metadata and JSON-LD. Product pages describe the two software applications, current versions, release notes and device screenshots. Support and legal pages provide breadcrumbs. FAQ structured answers come from visible page content. Free-install offers describe the download price, with Pro and provider terms in visible copy.

`d75d2ffe6b79c9c9f95139ee5aace958.txt` at the site root is the IndexNow key file; the 52 URLs were submitted to `https://api.indexnow.org/indexnow` after the 2026-12-21 release.

`sitemap.xml` lists all 52 canonical URLs and their language alternatives. `app-facts.json` contains factual topics with text and matching visible source links in all 13 languages. `llms.txt` and `llms-full.txt` provide additional source-linked references. Page heads link to the sitemap and facts. The release verifier checks the iOS timed trial and Mac usage policy independently.

GitHub Pages hosts this project under a path. Crawlers use `https://weizhichao1027-collab.github.io/robots.txt` for origin policy. The project's own `robots.txt` provides a useful sitemap reference at the project URL. Submit `sitemap.xml` through a verified Search Console property when account access is available. Site publication and automated checks establish deployment and content consistency. Search engines control indexing, ranking, rich results and AI citations.

Google's guidance for AI features uses crawlable, helpful text and structured data that agrees with visible content. It requires no special AI file or schema. The source-linked files here help retrieval and factual consistency. [Google AI features](https://developers.google.com/search/docs/appearance/ai-features), [multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), [robots.txt location](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt).
