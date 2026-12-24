# Mercedes-Benz CLS AR Gift

Proiect WebAR cu MindAR și poster A3. Posterul final furnizat de utilizator este salvat în `assets/source/poster_A3_final_user.png`; același PNG este folosit pentru posterul final, previzualizare, PDF și targetul MindAR.

URL public: <https://damiannnnnnnnnn.github.io/cls-ar-gift/>. GitHub Pages publică branch-ul `main` din rădăcina repository-ului.

## Fișiere principale

- `index.html` — experiența WebAR și comenzile pentru video.
- `targets.mind` — target compilat din posterul furnizat exact.
- `poster_A3_final.png`, `poster_A3_preview.png` — posterul furnizat, 3508 × 4961 px la 300 dpi.
- `poster_A3_final.pdf` — export A3 portret la 300 dpi, generat din același PNG.
- `assets/source/poster_A3_final_user.png` — sursa posterului folosită pentru target.
- `assets/ADR_23_AR.mp4` — videoclipul pentru experiența AR.
- `assets/qr_final.png` — QR separat către URL-ul public.

## Regenerare

`python create_poster.py --final` păstrează posterul sursă și exportă PNG-ul, previzualizarea și PDF-ul. Pentru target, încarcă `poster_A3_final.png` în [MindAR Image Targets Compiler](https://hiukim.github.io/mind-ar-js-doc/tools/compile/), apasă Start, apoi Download compiled și salvează rezultatul ca `targets.mind`.

Dacă posterul se schimbă, actualizează `assets/source/poster_A3_final_user.png`, regenerează exporturile și recompilă targetul din PNG-ul final exact. QR-ul încorporat în posterul furnizat a fost verificat pentru URL-ul public.
