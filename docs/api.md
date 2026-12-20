# Extension API

The application programming interface (API) is reachable at `http://app:8686/api/v1/` inside Compose. Use the `X-Api-Key` header for authenticated requests. The server assigns identifiers at runtime.

## Read the fixture

The container receives `APP_URL` for the server origin, `APP_API_KEY_FILE` for the generated key, `FIXTURE_MANIFEST` for the JSON fixture and `OUTPUT_DIR` for output. The manifest contains album, artist, track. The extension receives the exchange volume without a library or server config mount.

Save this check in the project directory. The bundled client adds the API path and header.

```python title="check.py"
from client import api, manifest
import json

fixture = json.loads(manifest.read_text())
assert fixture
print(api("system/status")["version"])
```

```sh
make test EXTENSION_RUNNER=alternate.py ASSERTION_HOOK=check.py
```

Expected output from this hook follows.

```text
4.0.0.5294
```

This example only checks connectivity. Replace the hook with an assertion about your extension's output. With no hook, the runner checks the reference effect.

## Reference behavior

The native QuartzIndexer derives from Newznab. plugin.py extracts matching host references and compiles only the plugin DLL. catalog.py stages /config/plugins/local/quartz/Lidarr.Plugin.*.dll while stopped. Supply a DLL, a ZIP containing DLLs, or PLUGIN_BUILD pointing to a Python script taking an output directory. The default registration expects Newznab fields, Quartz provider name and the search-only local release in stub.py. Replace registration and assertion scripts for a different contract. No release is grabbed.

## Replace the adapter

```sh
make test EXTENSION_RUNNER=local/my_adapter.py ASSERTION_HOOK=local/check.py
make test EXTENSION_OVERRIDE=local/compose.yaml
make test PLUGIN_PATH=local/Lidarr.Plugin.Example.dll INDEXER_IMPLEMENTATION=ExampleIndexer
```

Supply the local files first. An override can change the `extension` image or command. Keep the inherited exchange volume and internal network. Use trusted code only. The host executes build hooks with your permissions.
