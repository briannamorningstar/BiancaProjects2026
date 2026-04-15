# MFA Explainer

An educational web application built with Python, Flask, and HTML to explain multifactor authentication in a simple, interactive way.

## Run With `uv`

1. Install `uv` if it is not already available on your machine.
2. Create the environment and install dependencies:

```bash
uv sync
```

3. Run the application:

```bash
uv run flask --app app run --debug
```

4. Open the local address shown in the terminal, usually `http://127.0.0.1:5000`.

## Project Structure

```text
.
├── app.py
├── documentation/
├── pyproject.toml
├── README.md
├── static/
└── templates/
```

## Current Status

The project currently includes:

- a Flask application entry point
- a styled homepage introducing MFA
- project configuration for dependency management with `uv`
