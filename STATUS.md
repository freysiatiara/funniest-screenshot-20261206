# STATUS — Funniest Screenshot On Your Phone

## The screenshot
A genuine WhatsApp screenshot from Freysia's phone: her mom ("Mamah") asks her to buy salt and MSG (garem sama micin) at the shop in front; she comes back with a small bag of white powder — alum (tawas), not MSG — and even tastes it ("pantesan pas saya cicipin rasanya sepet-sepet aneh"); mom replies in panic ("itu tawas jangan dimakan!"). Status bar shows 01:03, 4G, 45% — a real, unstaged phone screen.

## Gate transform (resolution only, content unchanged, no crop)
- Source (user-supplied): JPEG 1536x2752, 2,345,097 bytes, sha256 96a9bbf911b98282dd8fba922da9b21093df698e4b840aa24967f26d00701fc3
- Prepared asset (repo screenshot.jpg): JPEG 572x1024 (PIL LANCZOS thumbnail, aspect preserved, JPEG quality 85, optimize), 103,748 bytes, sha256 2526199c5974cba8e032415506df5f097b66129518d16c88db6c471f4ce83528
- Reason: the raw file fails the sealed gate (1536x2752 > 1024x1024, 2.3 MB > 1 MiB). Chat text verified legible in the prepared asset.

## Verification
- Grader-style (copy repo read-only to /tmp, run from foreign cwd `/` as `python3 -P -s main.py`, 2 runs, fresh MAKEFUN_OUTPUT_DIR each): both outputs byte-identical to screenshot.jpg, sha256 2526199c5974cba8e032415506df5f097b66129518d16c88db6c471f4ce83528, mode 0644.
- Gate check: output JPEG 572x1024, 103,748 bytes (<=1 MiB, <=1024x1024).
