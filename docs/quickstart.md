# Quick start

From the extracted [release](https://github.com/willtheorangeguy/lidarr-test-harness/releases/tag/v1.0.0), use the following command. Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. Install .NET SDK 8.0.428 to compile the reference plugin.

```sh
python harness.py test
```

Exit code zero means the assertions passed. The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request. [Read the report](testing.md) for the assigned identifiers.
