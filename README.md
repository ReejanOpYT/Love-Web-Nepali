# Love Web (Nepali) 💖

![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Netlify](https://img.shields.io/badge/Netlify-00C7B7?style=for-the-badge&logo=netlify&logoColor=white)

A romantic "Will you be my Valentine?" style proposal web page, localized in **Neplish** (Nepali in Roman script) with English kept where the original was English. Features floating hearts, animated GIF stages, a runaway "No" button, a celebration video with confetti, romantic Nepali music (Sushant KC — *Bardali*), and a **heart-shaped QR code** generator for sharing.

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
- **Surprise button** (after Yes) — plays a smooth neon-heart video ("I love you" in 50 languages), regenerated with `python_heart_video.py`

## Customization

- Music: replace `music/nepali_romantic.mp3` and update `CUSTOM_MUSIC_FILE` in `index.html`.
- GIFs/images: drop files into `photos/` and update paths in the `stages` array.
- Celebration video: set `SUCCESS_MEDIA_FILE` in `index.html`.

## Credits

Original template: https://love.pdmnstudio.store/
Music: Sushant KC — *Bardali* (used for personal use).