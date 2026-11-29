# Verify the contribution bridge

The profile README displays a transparent SVG with light and dark variants. Each tile represents one calendar day, starting on the account creation date returned by GitHub. The generator reads the counts GitHub shows to signed-out visitors. Depending on the profile’s visibility settings, GitHub can include anonymized private or internal contributions in those counts. [GitHub contribution visibility settings](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/manage-visibility-settings-for-private-contributions-and-achievements).

The end date in the bridge is the latest calendar day returned at the time of the refresh. The profile calendar and the GitShine card each show a rolling 12-month window. GitShine refreshes on its own schedule and GitHub may cache the card. [GitShine card refresh information](https://gitshine.com/readme-stats).

## Refresh the artwork

From the repository root, run this command with Python 3.12 or newer and an internet connection. The generator uses Python's standard library and public GitHub data.

```bash
python scripts/build_contribution_bridge.py vxxqv
```

The generator writes `assets/contribution-bridge-light.svg` and `assets/contribution-bridge-dark.svg`. Open either file in a browser to inspect the result. The **Refresh contribution bridge** workflow is scheduled daily at 03:17 UTC and can also be run from the Actions tab. It commits the two SVG files to the default branch when the artwork changes.

The **CI** workflow also runs after a successful refresh on `main`. It verifies that both checked-in themes contain the same complete date range and contribution counts. You can also run CI directly from the Actions tab.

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
