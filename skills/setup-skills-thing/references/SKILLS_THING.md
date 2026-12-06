# Skills Thing

Consult the [project glossary](./GLOSSARY.md) when working with domain terms.

Edit the YAML block to select agents available on this machine. Use either `agent` for a named agent or `model` for a model selector. `provider` can disambiguate a `model`, and `effort` is optional. Use selectors and effort values supported by your harness.

An explicit choice in a request overrides this file. Interrogate inherits the configured Council roster when `reviewers` is empty. Each empty Why role inherits the first configured Council member. With no applicable project setting, each skill uses its usual defaults.

```yaml
council:
  members: []
  # Example: replace [] with a list such as:
  # members:
  #   - model: GPT Sol
  #     effort: high
  #   - model: Grok
  # Or use a single entry, such as {model: Claude Opus}.

interrogate:
  reviewers: []
  # Each reviewer can also specify focus, e.g. {agent: reviewer, focus: edge cases}.

why:
  investigator: null
  synthesizer: null
  # Example role override: {model: Claude Opus, effort: high}
```
