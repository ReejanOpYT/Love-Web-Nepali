# Love Web (Nepali) 💖

A romantic "Will you be my Valentine?" style proposal web page, localized in **Neplish** (Nepali in Roman script) with English kept where the original was English. Features floating hearts, animated GIF stages, a runaway "No" button, a celebration video with confetti, romantic Nepali music (Sushant KC — *Bardali*), and a **heart-shaped QR code** generator for sharing.

Cloned from https://love.pdmnstudio.store/ and customized for a Nepali audience.

## Preview locally

```bash
# Node (recommended)
node serve.js
# then open http://localhost:8080
```

Or any static server:

```bash
npx serve .
python3 -m http.server 8080
```

## Deploy to Vercel

1. Push this repo to GitHub (already done).
2. Go to https://vercel.com/new and import the `Love-Web-Nepali` repo.
3. Framework preset: **Other** (static site). No build command needed.
4. Output directory: leave empty (root). Root file is `index.html`.
5. Click **Deploy**. Vercel will serve `index.html` and all assets (`photos/`, `music/`).
6. After deploy, copy your live URL and paste it into the site's **Share / QR** button to generate a scannable heart-shaped QR code.

> `vercel.json` is not required; Vercel auto-detects static sites. If you add one, keep it minimal:
> ```json
> { "cleanUrls": true }
> ```

## Deploy to Netlify

1. Go to https://app.netlify.com/start and connect your GitHub repo, OR drag-and-drop the project folder into Netlify Drop.
2. Build settings:
   - **Build command:** (leave empty)
   - **Publish directory:** `.` (root)
3. Click **Deploy site**.
4. Netlify will serve `index.html` at the site root.
5. Use the live URL in the **Share / QR** button to create a heart-shaped QR code, then download/share it.

Optional `netlify.toml` (place in root) for SPA-style fallback:
```toml
[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
```

## Features

- Romantic Neplish + English text
- Floating heart particles
- 4-stage proposal flow with runaway "No" button
- Celebration modal with confetti + video
- Romantic Nepali music (Sushant KC — *Bardali*), plays on first "No"
- Music toggle
- **Heart-shaped QR code generator** (Share / QR button) — generate, download PNG, copy link

## Customization

- Music: replace `music/nepali_romantic.mp3` and update `CUSTOM_MUSIC_FILE` in `index.html`.
- GIFs/images: drop files into `photos/` and update paths in the `stages` array.
- Celebration video: set `SUCCESS_MEDIA_FILE` in `index.html`.

## Credits

Original template: https://love.pdmnstudio.store/
Music: Sushant KC — *Bardali* (used for personal use).