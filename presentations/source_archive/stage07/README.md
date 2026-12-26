# Stage 7 — original source archive

The original 14-page submitted PDF is 32,613,988 bytes, larger than the available upload limit. It is stored here in four **byte-exact binary parts**. For immediate reading, use the [complete 14-page PDF preview](../../previews/07_conclusion_validity.pdf).

To reconstruct the original after cloning this repository, run from this directory:

```bash
cat 07_conclusion_validity.pdf.part01 07_conclusion_validity.pdf.part02 07_conclusion_validity.pdf.part03 07_conclusion_validity.pdf.part04 > 07_conclusion_validity.pdf
```

For a cross-platform alternative:

```python
from pathlib import Path

parts = sorted(Path(".").glob("07_conclusion_validity.pdf.part*"))
assert len(parts) == 4
Path("07_conclusion_validity.pdf").write_bytes(b"".join(p.read_bytes() for p in parts))
```

SHA-256 of the reconstructed original:

```text
c96522b5ad86a2a091dab5daf67c41bd7013fc0dba46fa96ce02ff811dcd06d9
```

The preview contains all 14 pages and was compressed for browser viewing; it is not byte-identical to the original.
