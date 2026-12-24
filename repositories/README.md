# Repositories

External dependency list at `registries/repositories.json`. Do **not** vendor entire upstream repositories; pin versions, audit licenses, fetch only necessary code via the official package manager after explicit approval.

The technical subset of 15 libraries is documented in [registries/technical-tools.json](../registries/technical-tools.json) and [the adoption guide](../docs/TECHNICAL_TOOLCHAIN.md). All entries have `install: false`; the upstream references are not copied into this repository. Use the declared npm package names, not a blanket Git clone. Preserve the Astryx gitlink and existing resources.
