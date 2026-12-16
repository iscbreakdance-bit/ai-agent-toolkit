# Maintainer security checklist

## GitHub settings (manual)

- Enable dependency graph, Dependabot alerts and security updates.
- Enable secret scanning and push protection where offered.
- Enable private vulnerability reporting.
- Protect the default branch from deletion and force pushes. Consider requiring passing CI and pull requests when ready.
- Use two-factor authentication and keep recovery codes offline.
- Use the GitHub-provided no-reply email for future local commits and block pushes exposing private email addresses.

Configuration files in this repository do not automatically enable account or repository settings. Verify them in the GitHub interface.

## Before pushing

1. Confirm the working directory is the intended project root.
2. Review staged paths and changes with Git.
3. Run the core test suite.
4. Run the lightweight staged-content preflight from the repository root:

```sh
python -m agent_toolkit.publication_check
```

The preflight checks tracked index paths and limited common secret patterns. It does not display matching values. It is a heuristic, not a complete secret scanner. Ignored files can still be tracked or force-added. Never rely on this check alone.

If a real credential is exposed, revoke or rotate it promptly. Removing a file in a later commit is not enough to erase its history.

## External tools

Keep local servers bound to loopback where possible; verify whether model providers use cloud services. Do not grant agents broad filesystem access by default. Review MCP clients, dependencies and requested permissions.
