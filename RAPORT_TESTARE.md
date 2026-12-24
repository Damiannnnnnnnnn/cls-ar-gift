# Raport de testare

## Verificat

- Toate imaginile din `assets/source/` au fost inspectate; macheta de referință a fost tratată ca referință de compoziție, iar QR-ul ei decorativ a fost eliminat.
- Clipul local se deschide ca MP4, 720 × 1018 px la 24 fps; raportul lui coincide practic cu raportul posterului A3 portret.
- Posterul final are 3508 × 4961 px și metadate de 300 dpi. PDF-ul are o singură pagină A3 portret, 841,92 × 1190,64 pt.
- URL-ul public a răspuns cu pagina `Mercedes-Benz CLS | AR Experience` înainte de generarea QR-ului.
- `create_qr.py` a verificat răspunsul HTTP 200, apoi QR-ul generat a fost decodat exact la `https://damiannnnnnnnnn.github.io/cls-ar-gift/`.
- QR-ul a fost scanat și dintr-o randare PNG de 300 dpi a PDF-ului final; șirul decodat coincide cu URL-ul public.
- MindAR Image Targets Compiler a compilat PNG-ul final exact, inclusiv QR-ul; `targets.mind` are 754.665 bytes.
- Testul local HTTP confirmă răspunsul 200 pentru `index.html`, `targets.mind`, clip și poster.
- Verificarea publică finală a confirmat HTTP 200 și hash SHA-256 identic pentru pagină, target, video, QR, PNG final, preview și PDF.
- Sintaxa JavaScript a paginii trece `node --check`.

## Limite

- Recunoașterea, permisiunea camerei și redarea pe telefon fizic nu au fost testate cu un dispozitiv real.
- Fotografia sursă are 940 px lățime; decupajul folosit în poster a fost procesat și scalat pentru compoziție. Textul și pagina sunt rasterizate la 300 dpi, dar detaliul foto nu devine echivalent cu o fotografie nativă de 300 dpi.
- Nu a fost adăugat bleed; dimensiunea PDF-ului este exact A3.
