# Lidarr Test Harness

Find the Quartz release through a native C# indexer in Lidarr using an isolated Docker project.

## Key features

- Exercise Lidarr 4.0.0.5294 against artist, album and tagged FLAC track.
- Run your own adapter with the same disposable credentials and fixture manifest.
- Inspect the result after Docker removes the test volumes.

## Quick start

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. Install .NET SDK 8.0.428 to compile the reference plugin. From a [checkout or extracted release](installation.md), run the baseline.

```sh
python harness.py test
```

The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request.

## Where to next

- [Follow the first run](getting-started.md) to locate the result.
- [Replace the reference extension](api.md) to test your integration.
- [Investigate a failure](troubleshooting.md) before resetting the project.

## Support

[File an issue](https://github.com/willtheorangeguy/lidarr-test-harness/issues/new) with the runtime version and a redacted error.
