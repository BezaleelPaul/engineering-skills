# Provenance template

Copy into `metadata.yaml` and fill every field. `check_sources.py` enforces the
required parts.

```yaml
sources:
  - name: "Linux Device Drivers, 3rd ed. (Corbet, Rubini, Kroah-Hartman)"
    kind: open-book            # repository | paper | standard | textbook | course | documentation | regulation
    url: https://lwn.net/Kernel/LDD3/
    license: CC-BY-SA-2.0      # verify on the source page
    commit: ""                 # required for repositories
    used_for: procedures/driver-bringup.md#L12-L40
    note: "Chapter 2 structure informs the module loading steps."
```

## Field rules

| Field | Required | Rule |
|---|---|---|
| `name` | yes | author/title/year enough to find it |
| `kind` | yes | one of the kinds above |
| `url` | when online | prefer DOI, permalink or archived snapshot |
| `license` | yes | SPDX id, or `unknown` if unverified |
| `commit` | repositories | full or short SHA; branches move |
| `used_for` | recommended | path plus section/step |
| `note` | optional | what was taken (method, structure, data) |

## In-text citation

- Section 11 lists only sources that support a step.
- A verbatim excerpt is marked:

  ```md
  > Excerpt from <name>, <licence>. Unmodified.
  ```

- A derived table or figure says "adapted from" and names the licence.

## Repository-level

`ATTRIBUTION.md` lists any collection derived from external work, with the
upstream URL and licence. Taxonomy division files carry the same source fields,
so the map and the skills cannot drift apart.
