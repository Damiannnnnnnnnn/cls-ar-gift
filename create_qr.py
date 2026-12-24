"""Create the poster QR only after its exact public URL answers successfully."""
from pathlib import Path
import sys
from urllib.request import Request, urlopen

import cv2
import qrcode
from qrcode.constants import ERROR_CORRECT_H


ROOT = Path(__file__).resolve().parent
EXPECTED = "https://damiannnnnnnnnn.github.io/cls-ar-gift/"


def main() -> None:
    url = sys.argv[1] if len(sys.argv) == 2 else ""
    if url != EXPECTED:
        raise SystemExit(f"URL argument must equal the planned URL exactly: {EXPECTED}")

    request = Request(url, headers={"User-Agent": "CLS-AR-poster-check/1.0"})
    with urlopen(request, timeout=25) as response:
        body = response.read(200_000).decode("utf-8", "replace")
        if response.status != 200 or response.geturl() != url:
            raise SystemExit(f"URL did not verify exactly: status={response.status}, final={response.geturl()}")
        if "Mercedes-Benz CLS" not in body:
            raise SystemExit("The URL returned 200 but does not contain the expected site title.")

    qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H, box_size=12, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    image = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    output = ROOT / "assets" / "qr_final.png"
    image.save(output, dpi=(300, 300), optimize=True)

    decoded, points, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(output)))
    if decoded != url or points is None:
        output.unlink(missing_ok=True)
        raise SystemExit("Generated QR failed local decode validation.")
    print(f"Verified URL: {url}")
    print(f"QR decoded exactly: {decoded}")
    print(f"QR image: {output} ({image.width} x {image.height})")


if __name__ == "__main__":
    main()
