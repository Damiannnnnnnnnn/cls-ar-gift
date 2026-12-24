# Mercedes-Benz CLS AR Gift

Proiect WebAR cu MindAR, video ancorat pe imaginea posterului și poster plat A3. Sursa grafică este în `assets/source/`; fotografia decupată pentru compoziție este `assets/processed/masina_decupata.png`.

Starea curentă: macheta este în `poster_A3_working.png`. Repository-ul a fost creat; publicarea Pages, QR-ul și exporturile de tipar urmează. `targets.mind` este compilat din această machetă de lucru și va fi recompilat din imaginea finală exactă după ce QR-ul este adăugat.

## Fișiere

- `index.html` — pagina WebAR, păstrând codul și comenzile AR existente.
- `assets/ADR_23_AR.mp4` — video original furnizat (720 × 1018 px, 24 fps), cu raportul aproape identic cu A3 portret.
- `poster_A3_final.png` și `poster_A3_preview.png` — vor fi exportate după QR, 3508 × 4961 px la 300 dpi.
- `poster_A3_final.pdf` — va fi exportat A3 portret la 300 dpi.
- `targets.mind` — target de lucru acum; se compilează din nou din PNG-ul final exact.
- `assets/qr_final.png` — se generează după verificarea URL-ului public.
- `create_poster.py`, `create_qr.py` — scripturi de generare și validare a livrabilelor.

## Publicare GitHub Pages

Repository dorit: <https://github.com/Damiannnnnnnnnn/cls-ar-gift>

În GitHub Pages se selectează `Deploy from a branch`, branch-ul `main` și folderul `/(root)`. `.nojekyll` permite livrarea fișierelor statice. După publicare se verifică URL-ul <https://damiannnnnnnnnn.github.io/cls-ar-gift/> înainte de generarea QR-ului.

Pentru actualizare: înlocuiește fișierele din repository cu cele din această arhivă și publică schimbările pe `main`. Dacă posterul se schimbă, recompilarea `targets.mind` din PNG-ul final este obligatorie.

## Testare

Deschide URL-ul HTTPS pe telefon, acceptă permisiunea camerei și ține posterul complet în cadru. Clipul pornește mut, iar butonul „Activează sunetul” cere o interacțiune explicită. „Reia videoclipul” repornește clipul; la pierderea targetului, clipul se oprește. Testul pe telefon fizic trebuie notat separat de verificarea statică locală.

QR-ul din poster trebuie să decodeze exact la URL-ul public verificat. Nu folosi un QR până când pagina nu răspunde public cu HTTP 200.
