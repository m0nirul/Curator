# Curator

Curator automates the cleanup and archival of old log files based on defined retention policies.
Its primary purpose is to prevent disk space exhaustion and maintain system hygiene by automatically managing the log file lifecycle.

## Features

-   Scan specified directories for log files.
-   Delete log files older than a configurable age.
-   Archive (e.g., compress) log files older than a configurable age.
-   Policy definition through a simple configuration file.
-   Command-line interface for manual execution or scheduling.

## Installation

To get Curator up and running, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-org/curator.git
    cd curator
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    ```

3.  **Install the package in editable mode:**
    ```bash
    pip install -e .
    ```
    This will install `curator` along with its dependencies.

## Usage

Curator is designed to be run from the command line, referencing a policy configuration file.

1.  **Create a policy configuration file (e.g., `policies.toml`):**
    (A detailed example will be provided in a later commit, but it will define directories to scan and retention rules.)

2.  **Run Curator in dry-run mode to see what changes would be made:**
    ```bash
    curator --config policies.toml --dry-run
    ```

3.  **Execute Curator to apply the policies:**
    ```bash
    curator --config policies.toml
    ```

4.  **Get help on available commands and options:**
    ```bash
    curator --help
    ```
