# Project Context

## What This Project Is
This project is an MSTI Purchasing App built with Streamlit. It supports student purchase request submission, coordinator-side order and budget management, a built-in messaging workflow, and a small tip calculator utility.

## Tech Stack
- Python 3.11+
- Streamlit for the web interface
- SQLite for local data storage
- Pandas for table and data display
- JSON, regex, and standard Python utilities for validation and formatting

## Project Structure
- `app.py` -- Main Streamlit application entry point and UI logic
- `database.py` -- SQLite schema setup and CRUD helper functions
- `purchasing_app.db` -- Local SQLite database file
- `.cursorrules` -- Cursor project rules
- `CLAUDE.md` -- Claude Code project context and conventions

## Main Features
- **Student Portal**
  - Submit purchase requests
  - View running order total
  - Message Dorothy for help or follow-up
- **Coordinator Dashboard**
  - View and update budget summary
  - Review and edit order statuses
  - Mark instructor approval
  - Manage student message threads
- **Tip Calculator**
  - Calculate tip, total, and per-person split
  - Show a receipt summary with copy-to-clipboard support

## Data Model
This project currently uses three main database areas:
- `orders` -- Stores submitted purchasing requests, pricing, totals, status, and approval state
- `messages` -- Stores student/coordinator chat messages, read state, timestamps, and thread tags
- `budget` -- Stores the total available budget

## Development Commands
- Run the app: `streamlit run app.py`
- Install dependencies: `pip install -r requirements.txt`

## Coding Standards
- Follow PEP 8 style guidelines
- Use Python 3.11+ syntax and features
- Use type hints on function parameters and return values
- Write Google-style docstrings for all functions
- Use descriptive variable names
- Keep functions small and focused when possible
- Extract helper functions when logic becomes repetitive
- Preserve existing behavior unless a prompt explicitly requests a change

## Streamlit Conventions
- Keep `st.set_page_config()` at the top of `app.py`
- Use `st.sidebar` for navigation and global controls
- Use the main page area for page-specific UI
- Prefer practical layout patterns already used in the app:
  - `st.columns`
  - `st.container`
  - `st.expander`
  - `st.divider`
- Show user-facing feedback with:
  - `st.success()`
  - `st.info()`
  - `st.warning()`
  - `st.error()`
- Handle invalid input gracefully and never let bad user input crash the app
- Use `st.cache_data` when adding expensive derived computations or chart-preparation helpers

## Validation and Safety Rules
- Validate all user inputs before saving them
- Sanitize free-text inputs before database writes
- Keep current validation behavior for required text fields and URLs
- Require purchase links to be valid `http://` or `https://` URLs
- Preserve current limits for field lengths and message lengths
- When adding features, include sensible empty-state behavior and error handling

## Database Conventions
- Keep database access in `database.py`
- Do not place raw SQL queries in `app.py` unless explicitly requested
- Add new helper functions to `database.py` when introducing new persistence logic
- Keep schema changes minimal and deliberate
- Avoid breaking existing tables or field meanings without a clear migration need

## UI and Product Expectations
- Maintain the current three-page navigation structure:
  - Student Portal
  - Coordinator Dashboard
  - Tip Calculator
- Preserve the distinction between student-facing and coordinator-facing workflows
- Keep the UI readable, practical, and workflow-oriented
- Prefer clarity and maintainability over flashy design changes
- New dashboard features should align with the existing sections and styling

## Visualization Preferences
- Prefer Plotly for new interactive charts
- Use this color palette when charts are added:
  - `#1f77b4`
  - `#ff7f0e`
  - `#2ca02c`
  - `#d62728`
- Always include titles and axis labels when appropriate
- Place analytics visualizations in the Coordinator Dashboard unless otherwise requested
- For empty datasets, show a friendly informational message instead of an empty chart

## Important Notes
- This is a course project for TECHIN 510 at UW GIX
- The primary users are students submitting purchase requests and coordinators managing approval workflows
- When making changes, always verify that the app still runs with `streamlit run app.py`
- Do not remove or break existing order submission, dashboard, messaging, or budget functionality unless explicitly instructed
