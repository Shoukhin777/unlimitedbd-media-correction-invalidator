# UnlimitedBD Media Correction Invalidator

Created and owned by Shoukhin.

Compute which downstream media-stage approvals become stale after a requested correction to a versioned production dependency graph.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "stages": {
    "script": [],
    "audio": [
      "script"
    ],
    "edit": [
      "audio"
    ],
    "thumbnail": [],
    "release": [
      "edit",
      "thumbnail"
    ]
  },
  "changed": [
    "audio"
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Returns a deterministic invalidation plan only. Does not delete files, revoke approvals, edit media or publish revisions.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#MediaWorkflow #DependencyGraph #QualityControl #RevisionControl #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
