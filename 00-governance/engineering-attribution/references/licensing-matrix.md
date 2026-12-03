# Licence compatibility matrix

For a repository licensed **CC BY 4.0 (docs) + MIT (code)**.

| Source licence | Cite | Copy short excerpt | Copy code | Adapt/derive | Notes |
|---|---|---|---|---|---|
| Public domain / CC0 | yes | yes | yes | yes | mark as public domain |
| MIT / BSD-2 / BSD-3 | yes | yes | yes | yes | keep copyright notice |
| Apache-2.0 | yes | yes | yes | yes | keep NOTICE + patent grant |
| CC BY 4.0 | yes | yes | yes | yes | attribute, link licence |
| CC BY-SA 4.0 | yes | yes | yes | **copyleft on adaptation** | adapted text must stay BY-SA; do not mix into CC BY prose |
| MPL-2.0 | yes | yes | yes (file-level) | yes | modified MPL files stay MPL |
| LGPL-2.1/3.0 | yes | yes | **isolate** | yes with care | dynamic link boundary; not for pasted code |
| GPL-2.0/3.0 | yes | no | **no** | no | incompatible with MIT distribution |
| AGPL-3.0 | yes | no | **no** | no | network copyleft; avoid entirely |
| CC BY-NC-* | yes | research only | no | no | non-commercial blocks product use |
| CC BY-ND-* | yes | excerpt only | no | **no** | no derivative works |
| "All rights reserved" / no licence | cite only | no | no | no | describe the idea in your own words |
| Unknown | cite with `license: unknown` | no | no | no | verify before any reuse |

## Rules of thumb

- **Ideas are not copyrightable; expression is.** Reimplementing a method from a
  paper is normal engineering; copying its figures or prose is not.
- **A licence you did not verify is `unknown`**, which means no reuse.
- **Copyleft in a permissive repo is a distribution problem**, not a stylistic
  one: isolate it or don't use it.
- **Standards are usually all-rights-reserved.** Cite the clause number and
  summarise obligations; never paste the text.
- **Code from GitHub still needs its licence.** A public repo is not
  automatically reusable.

## When in doubt

Write the procedure from first principles, cite the source, and record the
decision in the skill's provenance block. A clean-room description with a
citation is always acceptable; a copied block with a guess is not.
