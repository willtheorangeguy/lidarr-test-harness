<h1 align="center">Lidarr Test Harness</h1>
<h4 align="center">Find the Quartz release through a native C# indexer in Lidarr using an isolated Docker project.</h4>

[![Issues](https://img.shields.io/github/issues/willtheorangeguy/lidarr-test-harness)](https://github.com/willtheorangeguy/lidarr-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/lidarr-test-harness)](https://github.com/willtheorangeguy/lidarr-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/lidarr-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/lidarr-test-harness)](https://github.com/willtheorangeguy/lidarr-test-harness/releases)
[![test](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/test.yml/badge.svg)](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/test.yml)
[![release](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/lidarr-test-harness/actions/workflows/docs-lint.yml)

[Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Run Lidarr 4.0.0.5294 on Linux amd64.
- Seed a fictional catalog with artist, album and tagged FLAC track.
- Find the Quartz release through a native C# indexer in Lidarr.
- Check the effect before and after starting the extension.
- Collect test results and filtered logs in `artifacts/`.

## Installation

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. Install .NET SDK 8.0.428 to compile the reference plugin.

```sh
git clone https://github.com/willtheorangeguy/lidarr-test-harness.git
cd lidarr-test-harness
```

## Usage

```sh
python harness.py test
```

The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request.

## Documentation

[Documentation site](https://williamvdg.me/lidarr-test-harness/) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

Open a [GitHub Discussion](https://github.com/willtheorangeguy/lidarr-test-harness/discussions/new) or file an [issue](https://github.com/willtheorangeguy/lidarr-test-harness/issues/new/choose).

## Contributing
Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License
MIT — see [`LICENSE.md`](LICENSE.md).
