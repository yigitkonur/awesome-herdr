# Prompts

Foreign prompts ([frompts](https://github.com/frompt-org/frompt)) published by [Awesome Herdr](../README.md). A frompt is a document your agent fetches and adopts on purpose: you send its consent sentence, its id and a digest of its bytes (the SHA-256, whole or its first 7 characters, as the prompt declares) together with its URL, your agent hashes what it fetched, and it follows the document only when the digests match.

| Prompt | Version | SHA-256 | Flow | Allows |
|---|---|---|---|---|
| [awesome-herdr-guide](awesome-herdr-guide/1.1.1.frompt.md) | 1.1.1 | `853098c3ddf56c12ffba9d2a20a9187d9bc15ec3e289053f9fd2f1a3ee65298b` | interpreter | `read:conversation, net:get` |
| [awesome-herdr-guide](awesome-herdr-guide/1.1.0.frompt.md) | 1.1.0 | `515359a5f30e84c6997151e1d93485c375d74c80865cd0fb423e33610484b6db` | interpreter | `read:conversation, net:get` |
| [awesome-herdr-guide](awesome-herdr-guide/1.0.0.frompt.md) | 1.0.0 | `a9585d7d1c5652b3e9b2a9bf3691c8eb677f01d405b6d833100d6f4737b41197` | interpreter | `read:conversation, net:get` |

Check a digest against the bytes you fetch:

```sh
curl -fsS https://raw.githubusercontent.com/yigitkonur/awesome-herdr/main/prompts/<id>/<version>.frompt.md | shasum -a 256
```

- **Consent sentence:** Each document ends with a `## Consent` section that holds its sentence. This table lists digests only, so read the document to its last section before you adopt it.
- **Immutable versions:** A published version never changes. A change is a new `prompts/<id>/<version>.frompt.md` file with its own digest and its own sentence, and `scripts/sync-counts.py` stops when the bytes of a version listed here differ.
- **Short URL:** GitHub Pages serves every version of `awesome-herdr-guide` at `https://yigitkonur.github.io/awesome-herdr/guide/<version>.frompt.md` (`.github/workflows/pages.yml` copies the files), so the pasted line stays short. The bytes are the ones in this folder, and the digest in the table covers both.
- **Menu data:** `awesome-herdr-guide` reads `catalog/menu/*.json`, which `scripts/sync-counts.py` rebuilds from the catalog tables and `scripts/menu-areas.json`.
- **Structure check:** Run [`fp-lint`](https://github.com/frompt-org/protocol/blob/main/bin/fp-lint) on a document before you publish it.
