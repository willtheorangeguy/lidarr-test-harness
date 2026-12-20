# Development

Start from the [source checkout](installation.md). Keep test inputs synthetic and run the alternate adapter after changing the manifest.

```sh
python -m compileall -q .
make test EXTENSION_RUNNER=alternate.py
```

The alternate script checks the server identity before delegating to the reference. Add a separate assertion when changing the intended effect. The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request.

## Upstream context

[Plugin guide](https://github.com/Servarr/Wiki/blob/master/lidarr/plugins.md), [Bandcamp](https://github.com/jtstothard/lidarr-plugin-bandcamp) and [loader paths](https://github.com/Lidarr/Lidarr/blob/develop/src/NzbDrone.Common/Extensions/PathExtensions.cs). The local staging and restart pattern avoids hosted releases.
All harness code is local. There is no sibling dependency or fake application.

## Documentation changes

Follow the [shared build instructions](https://github.com/willtheorangeguy/mkdocs/blob/main/ROLLOUT.md) to stage the theme and run `mkdocs build --strict`. Keep generated theme assets out of Git.
