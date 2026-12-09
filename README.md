# 🎈 Blank app template

## Overview

This repository is a minimal [Streamlit](https://streamlit.io/) starter app. It provides a blank `streamlit_app.py` entry point and a `requirements.txt`, so you can quickly build and deploy your own interactive Python web app.

A simple Streamlit app template for you to modify!

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://blank-app-template.streamlit.app/)

## Preview

`streamlit_app.py` renders a landing page: a hero banner, feature cards, a three-step "Edit, Save, Share" flow, a small widget demo, a call to action and a footer.

## Tech Stack

- Python 3.11 (from the devcontainer image)
- [Streamlit](https://streamlit.io/)
- `pip` with `requirements.txt`
- Dev Container / GitHub Codespaces (`.devcontainer/`)
- VS Code with the Python and Pylance extensions
- Custom CSS via `st.markdown` for the landing page styling

## Getting Started

**Prerequisites:** Python 3.11 (recommended), pip, git.

1. Clone the repository

   ```
   git clone https://github.com/tech-gue/blank-app.git
   cd blank-app
   ```

2. (Optional) Create a virtual environment

   ```
   python -m venv .venv
   source .venv/bin/activate     # macOS/Linux
   .venv\Scripts\activate        # Windows
   ```

3. Install the requirements

   ```
   pip install -r requirements.txt
   ```

4. Run the app

   ```
   streamlit run streamlit_app.py
   ```

   The app is served at http://localhost:8501.

**Codespaces:** open the repo in a Codespace. Dependencies install and the app starts automatically, with port 8501 opened as a preview.

## Project Structure

```
.
├── .devcontainer/devcontainer.json  # Codespaces / Dev Container config
├── .github/CODEOWNERS               # Code owners
├── .gitignore
├── LICENSE                          # Apache License 2.0
├── README.md
├── requirements.txt                 # Python dependencies
└── streamlit_app.py                 # The landing page
```

## Customizing the App

- Edit `streamlit_app.py`. The landing page is built from small functions (`hero`, `features`, `how_it_works`, `faq`, `call_to_action`, `footer`). Edit or delete any of them in `main()`; this is a template, so remove what you don't need.
- Change the accent colour in the CSS variables (`--accent`, `--accent-2`) at the top of the file.
- The app hot-reloads on save. Add new dependencies to `requirements.txt`.
- No environment variables or secrets are needed yet. See the [Streamlit secrets docs](https://docs.streamlit.io/develop/concepts/connections/secrets-management) when you do.

## Deployment

Deploy on [Streamlit Community Cloud](https://streamlit.io/cloud): choose this repository, branch `main`, and main file `streamlit_app.py`.

## Troubleshooting

- **Port already in use:** `streamlit run streamlit_app.py --server.port 8502`
- **`streamlit: command not found`:** activate your virtual environment, or re-run `pip install -r requirements.txt`.
- **Python version mismatch:** use Python 3.11, as in the devcontainer.
- **Landing page styling looks off:** hard refresh the browser. Styling can differ across Streamlit versions, since `requirements.txt` is unpinned.

## Contributing

Contributions welcome via pull request.

## License & Maintainers

Licensed under the Apache License 2.0, see [LICENSE](LICENSE). Code owners: [.github/CODEOWNERS](.github/CODEOWNERS).

## Resources

- [Streamlit docs](https://docs.streamlit.io/)
- [Component gallery](https://streamlit.io/components)
- [Community forum](https://discuss.streamlit.io/)
