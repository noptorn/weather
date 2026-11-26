---
name: weather-resource-loader
description: Select, load, and verify original Weather image references for cover, regional, summary, and onepage Image Prompts. Use when a Weather task needs the Thailand map, CTR style image, or SanhaTham branding.
---

# Weather Resource Loader

Read [resource rules](references/resource-rules.md) for role selection and [manifest](references/resource-manifest.json) for canonical assets. Use the active Weather Master Prompt and StyleSource. Forecast facts come from the weather evidence allowed by that workflow.

1. Determine the image role and actual map mode. Select the required resource IDs from the manifest. For a Content Pack, reuse a single selected Git commit for all references.
2. In the Git checkout, run `python scripts/load_resources.py --role cover --map-mode region` from this skill directory. Pass `--revision SHA` to reuse a commit, and `--no-logo` only when the user explicitly disables branding. Change the example role and map mode to match the job.
3. If the CLI is unavailable, read the original assets locally, from Project Sources, or from the authorized GitHub connector/raw URL. Only report a Git commit when known from evidence. Refuse to mix revisions in a pinned set. Follow the missing-reference rules in the reference.
4. Open required original images as images. Record pixel inspection separately from file metadata and separately from delivery to the generator. For a render, pass the actual image references through a supported tool; a URL in the prompt does not establish delivery.
5. Keep RESOURCE_CONTEXT in the audit: role, selected map mode, revision (or unknown), per-resource role, origin, filename, format/dimensions when known, inspection and generator delivery status, and any missing references. In each final Copy Target name the assets selected for that image and apply the active Master/Style rules.

Use the CLI output as a starting point for the audit, then update the inspection and delivery observations after performing those actions. Do not render images merely because the skill is invoked to prepare prompts.
