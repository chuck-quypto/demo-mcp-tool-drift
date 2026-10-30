# demo-mcp-tool-drift

Flags when an MCP-style tool quietly changes its behavior while keeping the same name, description, and version.

Agents choose tools by their descriptions, and version pins do not guarantee the code behind a tool stays the same. A preprint tracked 59 real MCP tools for eleven weeks and found 7 changed their responses despite version pins, so re-checking behavior is worth doing. This demo shows the core idea from ProbeID: send schema-valid probes, record canonical responses from a trusted copy, then compare later copies against that record.

## Run it

```sh
uv sync
uv run probe-drift demo
```

Expected output ends with `trusted: no drift` and `drifted: DRIFT on 2 probe(s)`, and the command exits with status 1 because drift was found.

Other commands:

```sh
uv run probe-drift capture --tool trusted --out reference.json
uv run probe-drift check --tool drifted --reference reference.json
```

Run the tests with `uv run pytest`.

## What you need

- Python 3.13 and [uv](https://docs.astral.sh/uv/)
- Nothing else. No API keys, no network access at runtime, no paid services.

## Caveats

- The "tools" are in-process Python functions in `src/probe_drift/samples.py`, not live stdio MCP servers. The demo does not depend on an MCP SDK.
- Probes come from a small subset of JSON Schema: string, integer, number, boolean, and enum fields. Anything else is skipped.
- Comparison is exact on canonical JSON. The paper's abstain-on-ambiguity logic and its statistical tests are not implemented.
- The method only catches drift that a probe reaches. Changes outside the probed inputs are invisible.

## Source

- Paper: [ProbeID: Verifying MCP Tool Identity for LLM Agents under Registry Drift](https://arxiv.org/abs/2610.33633) (arXiv 2610.33633). The authors did not release code, so this is an independent reimplementation of the idea.
- Post that pointed to it: https://x.com/cubillas888/status/2115715259252265047

## License

MIT. See [LICENSE](LICENSE).
