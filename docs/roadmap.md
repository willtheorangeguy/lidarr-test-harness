# Roadmap

## Coverage limits

The verified target is Lidarr 4.0.0.5294 on Linux amd64. Other versions require a new schema and behavior check. The fixture bypasses public metadata services. Offline file associations leave import and matching untested.

## Evaluate a future pin

Review the upstream schema and update the runtime expectation together with the image digest in a separate checkout. Run `python harness.py test` against fresh volumes and inspect the [test results](testing.md) before proposing the change.
