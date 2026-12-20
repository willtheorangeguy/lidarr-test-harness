# Testing

## Baseline

```sh
python harness.py test
```

The runner checks valid and invalid credentials, compares two seed manifests, requires the effect to be absent before starting the extension and then checks the positive result. The search returns `Quartz Meadow - Amber Valley (2024) FLAC` from `Quartz` and the local provider records a request.

## Connect events

Connect Test delivers eventType and instanceName plus artist, albums and applicationUrl.
Only the Test delivery was exercised. No real import webhook is claimed.

## Diagnostics

Read `artifacts/<project>/result.json` for runtime, image and fixture data. The current source also writes `junit.xml`. Filtered container logs appear in `docker.log`. Review them before posting publicly.
