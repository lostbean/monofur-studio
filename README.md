# Monofur Studio

An unofficial adaptation of Tobias B. Köhler’s [Monofur](https://www.dafont.com/monofur.font) for code and writing. The rounded letters and dotted zero carry over from the original.

[Try the interactive specimen](https://onedgy.com/lab/monofur-studio/) · [Download 3.004 beta](https://github.com/lostbean/monofur-studio/releases/download/v3.004-beta/Monofur-Studio-3.004-Beta.zip)

![Weight scale, symbols and small text](preview.png)

## Install

Unzip the release and choose either the two variable TTF files in Variable or the twelve hinted TTF files in Desktop. Both sets share the same family name. The Web folder contains WOFF2 files and CSS.

Try weight 350 for reading and 600 for emphasis. The variable range is 200–700. Enable discretionary ligatures with OpenType feature `dlig` for `|>`, `===`, `!=`, `->`, `=>`, `<=` and `>=`. The `zero` feature switches to a slashed zero.

## Build and test

Use Python 3.13. Obtain the original archive from the designer’s [DaFont listing](https://www.dafont.com/monofur.font) and place monof55.ttf and monof56.ttf at the repository root. Keep the accompanying monof_tt.txt notice.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p masters kit/Desktop kit/Variable kit/Web
cp monof_tt.txt kit/
python build.py
python finish.py
python qa.py
```

The build writes fonts to kit. The specimen uses the two variable WOFF2 files and studio.css in specimen/. Serve that directory with any static web server. The release includes an offline specimen and visual proofs.

See [validation results](checks.txt) for remaining advisories. The spacing table includes zero-width combining marks. Some editors may clip operators that span cells. Native editor testing is ongoing.

## Attribution and permissions

Original Monofur © 2000 Tobias B. Köhler. This independent adaptation changes weights, outlines, metrics, multilingual support and OpenType features. It is unaffiliated with the original designer.

The [original notice](monof_tt.txt) permits redistribution with the notice and does not explicitly address modifications. Keep the notice with the fonts. No additional font license or designer endorsement is claimed.
