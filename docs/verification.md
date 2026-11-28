# Verify the project and inspect an example

## Install and check

From the repository root, use Python 3.12. A fresh virtual environment keeps the check independent of other projects.

```bash
python -m venv .venv
# macOS or Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install Pillow==11.3.0
python -m unittest discover -s tests -v
```

The tests verify the contribution calendar layout and streak calculation on synthetic data. The separate scheduled workflow refreshes the GitHub calendar image.

## Example

Open the README preview to see the contribution snapshot and portfolio link.

Use this repository for issues with the profile or its activity graphic. Project-specific questions belong in the corresponding project repository.

For the full workflow and project context, see the [README](../README.md).
