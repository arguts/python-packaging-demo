# Python packaging demo

A Python packaging experiment. The application currently prints `Hello, world!`. The interesting part is how the same entry point connects to a command-line script and a Windows build.

## Follow the code

1. [pyproject.toml](pyproject.toml) registers the `packaging-demo` command and includes the package assets.
2. [main.py](src/packaging_demo/main.py) sets up exception handling and calls the function in [core.py](src/packaging_demo/core.py).
3. [main.spec](main.spec) tells PyInstaller which entry point and assets to bundle. The [release workflow](.github/workflows/build.yaml) defines the Windows build.

## Try the core function

From the repository root, run this with Python 3 to try the greeting in isolation.

```sh
python -c "from src.packaging_demo.core import greet; greet()"
```

This calls only the greeting. Running the full entry point also initializes local configuration, cache and log directories through [paths.py](src/packaging_demo/paths.py).
