# Troubleshooting

## Docker cannot connect

Run `docker version`. If only the client appears, start the Linux engine before retrying.

## Project already in use

A test refuses an existing project. Clear the project override or select a fresh name. To inspect a retained failure, substitute its printed name in these commands.

```sh
make logs PROJECT_NAME=lidarr-example
make reset PROJECT_NAME=lidarr-example
```

Reset permanently deletes that project's test data.

## Unexpected extension effect

Inspect `result.json` and `docker.log` under the project artifact directory. The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request. Verify your runner reads the current manifest and your assertion targets the same item.

## Version mismatch

Check the [image reference](configuration.md). The harness expects 4.0.0.5294. Remove the override and start a fresh project.
