# Mercedes-Benz CLS AR Gift

Proiect WebAR cu MindAR, video ancorat pe imaginea posterului și poster plat A3. Sursa grafică este în `assets/source/`; fotografia decupată pentru compoziție este `assets/processed/masina_decupata.png`.

Starea curentă: posterul final, QR-ul și targetul MindAR sunt generate. URL public: <https://damiannnnnnnnnn.github.io/cls-ar-gift/>. Pages folosește `main` și rădăcina repository-ului.

## Fișiere

- `index.html` — pagina WebAR, păstrând codul și comenzile AR existente.
- `assets/ADR_23_AR.mp4` — video original furnizat (720 × 1018 px, 24 fps), cu raportul aproape identic cu A3 portret.
- `poster_A3_final.png` și `poster_A3_preview.png` — vor fi exportate după QR, 3508 × 4961 px la 300 dpi.
- `poster_A3_final.pdf` — va fi exportat A3 portret la 300 dpi.
- `targets.mind` — target de lucru acum; se compilează din nou din PNG-ul final exact.
- `assets/qr_final.png` — se generează după verificarea URL-ului public.
- `create_poster.py`, `create_qr.py` — scripturi de generare și validare a livrabilelor.
- `requirements.txt` — dependențele Python pentru export.
- `verify_local.py`, `verify_live.py` — verificări HTTP locale și publice.

## Publicare GitHub Pages

Repository dorit: <https://github.com/Damiannnnnnnnnn/cls-ar-gift>

În GitHub Pages se selectează `Deploy from a branch`, branch-ul `main` și folderul `/(root)`. `.nojekyll` permite livrarea fișierelor statice. După publicare se verifică URL-ul <https://damiannnnnnnnnn.github.io/cls-ar-gift/> înainte de generarea QR-ului.

Pentru actualizare: înlocuiește fișierele din repository cu cele din această arhivă și publică schimbările pe `main`. Dacă posterul se schimbă, recompilarea `targets.mind` din PNG-ul final este obligatorie.

Pentru regenerarea materialelor: `python -m pip install -r requirements.txt`, apoi `python create_qr.py https://damiannnnnnnnnn.github.io/cls-ar-gift/` și `python create_poster.py --final`. Targetul se recompilează din `poster_A3_final.png` cu [MindAR Image Targets Compiler](https://hiukim.github.io/mind-ar-js-doc/tools/compile/).

## Testare

Deschide URL-ul HTTPS pe telefon, acceptă permisiunea camerei și ține posterul complet în cadru. Clipul pornește mut, iar butonul „Activează sunetul” cere o interacțiune explicită. „Reia videoclipul” repornește clipul; la pierderea targetului, clipul se oprește. Recunoașterea pe telefon fizic nu a fost executată în această sesiune.

QR-ul din PDF-ul final a fost decodat și corespunde URL-ului public.
