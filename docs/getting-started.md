# Getting started

## Prerequisites

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. Install .NET SDK 8.0.428 to compile the reference plugin. Check the tools before starting Docker.

```sh
python --version
docker version
docker compose version
dotnet --list-sdks
```

Look for a Linux server in Docker's output. The tested platform is amd64.

## Install

Download [harness.zip](https://github.com/willtheorangeguy/lidarr-test-harness/releases/download/v1.0.0/harness.zip) and extract it into a new directory. Open that directory. See [installation](installation.md) for source builds.

## First run

1. Run `python harness.py test`. The runner prints a project name starting with `lidarr-`.
2. Run `python -m json.tool artifacts/lidarr-example/result.json` with the printed project name in place of `lidarr-example`. Look for `"passed": true`.

## What just happened

The runner checks authentication, seeds the catalog and measures the effect before and after running the adapter. The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request.

## Next steps

[Keep a development project](usage.md) or [run a different extension](api.md).
