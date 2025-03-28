# XSS Simulation Labs

> **Warning:** This project is intentionally vulnerable for educational purposes ONLY. Do not deploy this code in production!

## Overview

This project contains six levels of vulnerable XSS simulations:
1. **Level 1 – Hello, world of XSS:** Reflected XSS (unsanitized GET parameter).
2. **Level 2 – Persistence is key:** Stored XSS (client-side localStorage).
3. **Level 3 – That sinking feeling...:** DOM-based XSS (using location.hash).
4. **Level 4 – Context matters:** DOM-based XSS using an unsanitized timer parameter.
5. **Level 5 – Breaking protocol:** Reflected XSS via URL parameters in a signup flow.
6. **Level 6 – Follow the 🐇:** DOM-based XSS via external script inclusion controlled by the URL fragment.

## Directory Structure

- `static/` – Contains common JavaScript, CSS, and image assets.
- `level1/` through `level6/` – Each folder contains the code for one lab level.
- Each level folder contains a Python file (using webapp2) and an optional `app.yaml` if using the Google App Engine development server.

## Requirements

- **Python 2.7** with the [webapp2](https://webapp-improved.appspot.com/) framework (or convert to Flask for Python 3).
- If using Google App Engine: the [Google App Engine SDK for Python 2.7](https://cloud.google.com/appengine/docs/standard/python/download) is required.
- Alternatively, you may convert the code to Flask for a more modern setup.

## Running the Labs

### Option 1: Using Google App Engine Development Server

1. Install the Google App Engine SDK for Python 2.7.
2. In each level folder (e.g., `level1/`), ensure there is an `app.yaml` file (provided above).
3. From the project root (`xss_simulation/`), run:
