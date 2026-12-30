# Installation and runtime prerequisites

## Offline pattern

The bundled Recon-ng module-result fixture is processed with Python's standard library. It does not require Recon-ng, a target, network access, or module API keys:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Recon-ng framework

The README describes Recon-ng as part of the historical fleet tooling but does not identify an exact version or pin its Python dependencies. Use the official [Recon-ng project](https://github.com/lanmaster53/recon-ng), select and record an exact release/commit, and follow that release's documented setup process in a dedicated isolated environment. Do not infer compatibility from the offline fixture or install an unpinned moving branch for reproducible use.

Resource scripts must be reviewed before execution; the README identifies a known hang if a resource script omits its terminating `exit`. Live modules can query external services and may require API keys. Keep keys outside the repository, use only authorized target scope, and do not execute module operations as part of installation verification.

**Status: offline fixture runnable; Recon-ng version/dependency lock and live module behavior remain unverified.**
