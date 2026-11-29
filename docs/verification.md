# Verify the contribution bridge

The profile README displays a transparent SVG with light and dark variants. The bridge uses the public GitHub contribution calendar, starting on the day the account was created. Each tile represents one calendar day.

## Refresh the artwork

From the repository root, run this command with Python 3.12 or newer and an internet connection. The generator uses Python's standard library and public GitHub data.

```bash
python scripts/build_contribution_bridge.py vxxqv
```

The generator writes `assets/contribution-bridge-light.svg` and `assets/contribution-bridge-dark.svg`. Open either file in a browser to inspect the result. The **Refresh contribution bridge** workflow runs daily at 03:17 UTC and can also be run from the Actions tab. It commits the two SVG files to the default branch when the artwork changes.

## Install and check

From the repository root, use Python 3.12. A fresh virtual environment keeps the check independent of other projects.

```bash
python -m venv .venv
# macOS or Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install Pillow==11.3.0
python -m unittest discover -s tests -v
```

The test suite includes synthetic checks for the older calendar layout and streak calculation. Pillow is required for those tests.

## Example

Open the README preview to see the contribution snapshot and portfolio link.

Use this repository for issues with the profile or its activity graphic. Project-specific questions belong in the corresponding project repository.

For the full workflow and project context, see the [README](../README.md).
