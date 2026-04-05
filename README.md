# Week 1 Lab Manual: Welcome to Agentic Coding

## Component A: Staff Interview

# Interview Notes — Dorothy, MSTI Program Coordinator

 **University of Washington · Project Order Management**

---

## Direct Quotes

> "Give me all the information that I need — an easy way for a student to interact with me."

> "Maybe eventually not able to get away from Excel."

---

## Surprises

- **Volume is very high:** 20–150 orders/month over just 3 months — far more than expected for a single coordinator.
- **Students currently directly edit a shared Excel sheet** — no form or gating at all, making data integrity almost impossible.
- **Amazon and non-Amazon orders need separate workflows**, but Dorothy is handling both manually with no separation today.
- **Physical receipts must be scanned and digitized** — if missing, the front desk must hunt for digital copies online.

---

## Current Workarounds

- Shared Excel sheet (students edit directly)
- Google Forms (tried — too many incomplete submissions)
- Business Amazon account for easier tracking
- Manual receipt scanning at front desk
- Email/memory for non-Amazon follow-ups

> Instructor approval happens informally ~once per week. Budget tracking is manual and variable. Lost/delayed packages (e.g. DigiKey) require ad-hoc student contact.

---

## What Success Looks Like (Dorothy's Words)

> "Streamline it — auto-submit, Excel tabs per category, totals calculated automatically, receipts scanned at the box, returns and refunds deducted from the team's budget automatically."

---

## User Journey Map

**Step 1 — Student identifies a need and opens the shared Excel sheet**

- ⏱ Minutes | 📄 Shared Excel
- ⚠️ Risk: no validation, wrong columns, incomplete data

**Step 2 — Student fills in order details (often incomplete — missing shipping, taxes, link)**

- ⏱ Minutes–hours | 📄 Excel / memory
- ⚠️ Risk: form submitted without all required fields

**Step 3 — Dorothy reviews submissions ~weekly, flags incomplete or unclear orders**

- ⏱ Hours/week | 📄 Excel + email
- ⚠️ Risk: back-and-forth delays; orders miss deadlines

**Step 4 — Instructor reviews and approves purchases (once per week cycle)**

- ⏱ 1–7 days | 📧 Email / in-person
- ⚠️ Risk: approval not formally recorded; can be forgotten

**Step 5 — Dorothy places order (Amazon business account or non-Amazon vendor)**

- ⏱ Minutes per order | 🌐 Amazon / supplier site
- ⚠️ Risk: non-Amazon orders harder to track; no unified log

**Step 6 — Package arrives; front desk scans receipt into a box**

- ⏱ Days–weeks | 📦 Physical + scan
- ⚠️ Risk: receipt missing → must find digital copy; package lost in transit or on-site

**Step 7 — Dorothy reconciles receipts, updates budget, flags returns/refunds/lost packages**

- ⏱ Hours/month | 📄 Excel + memory
- ⚠️ Risk: returns or delayed orders (DigiKey) may not get removed from budget; students not notified

**Step 8 — Dorothy contacts student if order is delayed, lost, or needs action**

- ⏱ Ad hoc | 📧 Email / Slack
- ⚠️ Risk: no systematic notification; relies on Dorothy's memory

---

## Problem Statement

When **Dorothy needs to manage 20–150 project supply orders per month** for MSTI students, she currently relies on **a shared Excel sheet that students edit directly, paper receipts, and manual budget reconciliation**, which causes **incomplete submissions, missed approvals, untracked returns and lost packages, and hours of manual cleanup each week**.

## Component B: Lab

# AI Usage Log — MSTI Order Management App

---

## Interaction 1 — Interview Notes Synthesis

### Prompt

> here are all the notes I had for interviewing Dorothy... handle every
> single item, amazon purchases and non-amazon, keep track of all the
> orders using excel sheets, review it, approve process, every instructor
> needs to approve purchases, 20-150 orders per month for 3 months...

### What the AI Produced

Claude generated a fully structured visual interview document including:

- Two direct quotes pulled from my notes
- Four "surprise" findings formatted as cards
- Current workarounds as tagged pills
- A numbered 8-step user journey map with time estimates, data locations,
and risk flags per step
- A problem statement:
  > "When Dorothy needs to manage 20–150 project supply orders per month
  > for MSTI students, she currently relies on a shared Excel sheet that
  > students edit directly, paper receipts, and manual budget
  > reconciliation, which causes incomplete submissions, missed approvals,
  > untracked returns and lost packages, and hours of manual cleanup
  > each week."

### Did It Work on the First Try?

✅ Yes, but still needs tweaks. The structure was solid but the raw notes
were messy and unorganized — I had to review the output carefully to make
sure nothing got dropped or misinterpreted from my original notes.

---

## Interaction 2 — Defining the App Prompt

### Prompt

> Your prompt should describe an app that addresses the onboarding problem
> from your interview. Use your problem statement as a starting point.
> Before you type: Take time to answer this question: "Who would use this
> app, and for what?"

### What the AI Produced

Claude asked me a clarifying question about who the primary user was, then
generated a detailed two-sided app prompt covering:

**Student portal:**

- Validated order submission form with all required fields
- Live messaging thread to contact Dorothy

**Dorothy's dashboard:**

- Order inbox table with full pipeline status
- Real-time budget summary bar
- Messages inbox with unread flagging
- Filters by team, supplier type, and status
- Manual order entry

### Did It Work on the First Try?

✅ Yes, but still needs tweaks. The first draft focused mostly on Dorothy's
dashboard. I had to follow up to add that students also needed an easy way
to reach Dorothy directly, which led to another round of clarification
before the student-facing messaging feature was included.

---

## Interaction 3 — Formatting Interview Notes in Markdown

### Prompt

> write this part in markup format
> [pasted the full raw text of the interview notes including direct quotes,
> surprises, workarounds, user journey steps, required fields, and
> problem statement]

### What the AI Produced

A complete Markdown document with:

- `##` section headers for each category
- Blockquotes (`>`) for Dorothy's direct quotes
- A `| Field | Description |` table for required order fields
- Bold step titles and bullet sub-points for the user journey map
- Emoji icons for time, data source, and risk per step
- A bolded problem statement at the end

### Did It Work on the First Try?

✅ Yes, but still needs tweaks. The Markdown rendered correctly but the
user journey steps came out a bit dense. I would go back and break each
step into cleaner sub-bullets to make it easier to scan quickly.

---

## Accessibility Check — Color Contrast

**Tool used:** WebAIM Contrast Checker


| Element   | Text Color | Background Color | Contrast Ratio | Pass/Fail |
| --------- | ---------- | ---------------- | -------------- | --------- |
| Body text | #31333F    | #FFFFFF          | 12.53:1        | ✅ Pass    |


### Accessibility Check — Semantic Headings

### Check 1: Exactly one `st.title()` per view


| View                  | Title Used                                     | Result |
| --------------------- | ---------------------------------------------- | ------ |
| Student Portal        | `st.title("Student Portal - Purchasing Form")` | ✅ Pass |
| Coordinator Dashboard | `st.title("Coordinator Dashboard (Dorothy)")`  | ✅ Pass |


Since only one view renders at a time (controlled by the sidebar radio),
there is always exactly one `st.title()` on screen at a time.

---

### Check 2: Major sections use `st.header()`

**Student Portal:**


| Heading                  | Code                                       | Result |
| ------------------------ | ------------------------------------------ | ------ |
| Order Submission Form    | `st.header("1. Order Submission Form")`    | ✅ Pass |
| Live Messaging & Support | `st.header("2. Live Messaging & Support")` | ✅ Pass |


**Coordinator Dashboard:**


| Heading        | Code                          | Result |
| -------------- | ----------------------------- | ------ |
| Budget Summary | `st.header("Budget Summary")` | ✅ Pass |
| Order Inbox    | `st.header("Order Inbox")`    | ✅ Pass |
| Messages Inbox | `st.header("Messages Inbox")` | ✅ Pass |


---

### Check 3: Subsections use `st.subheader()`


| Subheading                       | Parent Section           | Result |
| -------------------------------- | ------------------------ | ------ |
| `"Conversation with Dorothy"`    | Live Messaging & Support | ✅ Pass |
| `"Student Threads"`              | Messages Inbox           | ✅ Pass |
| `"Chat with {student} ({team})"` | Messages Inbox           | ✅ Pass |


---

### Check 4: No heading levels skipped

The hierarchy follows a strict order throughout the entire app:

## Component C: System Architecture & Design

### System Architecture Diagram

Order Management Approval Architecture Diagram

---

### Design Decision Log


| Field                                  | Your Entry                                                                                                                                                                                                                                                                                                                                                   |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Decision**                           | Keep everything in one `app.py` file with a separate `database.py` for database logic, rather than splitting the UI into multiple feature files                                                                                                                                                                                                              |
| **Alternatives considered**            | Split into multiple files: `student_portal.py`, `coordinator_dashboard.py`, `budget.py`, `messaging.py` — each handling one feature area independently                                                                                                                                                                                                       |
| **Why you chose this**                 | The app was built rapidly in a single session using Cursor. Keeping one file made it easier to see the full app at once, debug quickly, and avoid import errors between files. Cursor also defaulted to generating everything in `app.py` and only separated the database layer into `database.py` naturally                                                 |
| **Trade-off**                          | `app.py` is now long and harder to navigate as the app grows. If five more features were added (e.g. receipt scanning, notifications, reporting, export to Excel, admin settings), scrolling through one file would become unmanageable. It also makes collaboration harder — two people editing `app.py` at the same time would cause conflicts             |
| **When would you choose differently?** | If the app grew beyond ~300–400 lines, or if a second developer joined the project, splitting into multiple files would become necessary. A production version of this app should have separate modules for the student portal, coordinator dashboard, budget logic, and messaging — each imported into a main `app.py` that only handles routing and layout |


---

### Reflection

Cursor produced a single `app.py` by default and separated only the
database logic into `database.py` on its own. I accepted that structure
because at the current scale (~300 lines) the single file is still
navigable. The constraint that drove this decision was speed — during
a one-week build, getting a working app mattered more than perfect
file organization.

## Component D: Testing & Validation

### Smoke Test — MSTI Order Management App

---

### Step 1: App Startup

**Command run:**

```bash
streamlit run app.py
```

**Result:** App opened in browser at `http://localhost:8501` with no
error messages in the terminal or on the page. ✅

---

### Step 2 & 3: Feature Tests


| #   | Feature Tested        | Action You Took                                                                        | Expected Result                                                     | Actual Result                                                      | Pass/Fail |
| --- | --------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------ | --------- |
| 1   | Order submission form | Clicked "Submit Order" with all fields left blank                                      | App shows an error message asking to fill out all required fields   | Error message appeared: "Please fill out all required fields"      | ✅ Pass    |
| 2   | Running order total   | Entered Quantity: 3, Unit Price: $25.00, Shipping: $5.00                               | Running total displays $80.00 (3 × 25 + 5)                          | Total updated in real time showing $80.00                          | ✅ Pass    |
| 3   | Budget summary bar    | Switched to Coordinator Dashboard, set total budget to $5,000                          | All 5 budget metrics update — Total Budget shows $5,000             | Metrics updated correctly after clicking "Update Budget"           | ✅ Pass    |
| 4   | Order status change   | Changed an order status from "Pending Review" to "Approved" and clicked "Save Changes" | Order table refreshes with updated status, approved spend increases | Status updated and budget bar recalculated correctly               | ✅ Pass    |
| 5   | Live chat messaging   | Typed a message in student portal chat and clicked "Send Message"                      | Message appears in the chat thread with timestamp                   | Message appeared instantly with correct sender label and timestamp | ✅ Pass    |
| 6   | Filter by supplier    | In Coordinator Dashboard, deselected "Amazon" from supplier filter                     | Only Non-Amazon orders remain visible in the order table            | Table filtered correctly, Amazon orders hidden                     | ✅ Pass    |


---

### Summary


| Total Tests | Passed | Failed |
| ----------- | ------ | ------ |
| 6           | 6      | 0      |


**All smoke tests passed.** The app starts without errors, all core
features function as expected, and no crashes occurred during testing.

### Screenshot

Testing Screenshot

## Component E: Applied Challenge — The GIX Wayfinder

# GIX New Student Guide — Documentation

---

## 1. I/P/O Architecture Diagram

## Wayfinder Diagram

## 2. Edge-Case Validation Notes

### Edge Case 1 — Empty search query

**What happens:** The user opens the app and submits nothing,
or clears the search bar after typing.

**How the app handles it:** `faq_matches_query()` returns `True`
for every entry when the stripped query is an empty string,
so all 15 FAQs are shown with the pill reading
"15 FAQs shown — type to filter."

**Why it matters:** If an empty query returned zero results,
the app would look broken on first load — the student would
see a blank page with no indication that content exists.
Defaulting to "show everything" is the correct behavior for
a browse-first, search-second tool like a student guide.

---

### Edge Case 2 — Search term with no matches

**What happens:** The user types a term that does not appear
in any question, answer, or tag — for example `"skateboard"`
or `"swimming pool"`.

**How the app handles it:** `filtered` becomes an empty list,
`n = 0`, and the app renders:

```
st.info("No matches. Try a shorter word or a different topic.")
```

The function returns early so no empty category headers render.

**Why it matters:** Without this guard, the app would silently
render nothing below the result pill — no cards, no message —
leaving the student confused about whether the app is broken
or the topic genuinely does not exist. An explicit info message
communicates intent and guides the user toward a recovery action.

---

## 3. `assert` Statement for Data Integrity

**Location in code:** Inside `faq_matches_query()` and `main()`,
the tags field is asserted to be a list before iteration:

```python
tags = faq["tags"]
assert isinstance(tags, list)
return any(q in str(t).lower() for t in tags)
```

And again in the display loop:

```python
tags = faq["tags"]
assert isinstance(tags, list)
tag_line = ", ".join(str(t) for t in tags)
```

**Why it matters:** The FAQ data is a list of dictionaries typed
as `dict[str, str | list[str]]`. If a future contributor
accidentally writes a tag as a plain string instead of a list
(e.g. `"tags": "bike"` instead of `"tags": ["bike"]`), iterating
over it would produce one character per iteration — silently
producing wrong output. The `assert` catches this at runtime
immediately rather than letting bad tag data corrupt search
results or display.

---

## 4. Prompt Log

### Initial Prompt (given to Cursor)

> Build a Streamlit app called "GIX New Student Guide" that helps
> incoming students find answers to common onboarding questions.
> Organize information into 5 categories: Facilities, Equipment,
> Room Booking, Printing, and Parking. Include a search bar that
> filters questions and answers as the user types. Use a clean,
> simple layout. Populate it with 15 sample FAQ entries based on
> common new-student questions about the makerspace, bike storage,
> free printing, quiet study spaces, room booking, equipment loans,
> 3D printers, laser cutters, and parking permits. Each FAQ entry
> should have a question, a detailed answer, and a list of tags.
> Group results by category with expandable cards. Show a live
> result count that updates as the user searches. No database
> needed — store all FAQ data in a Python list of dictionaries
> inside the app.

**What Cursor produced:** A working app with all 15 entries,
search filtering, category grouping, expandable cards, and a
result count pill. The structure matched the prompt closely.

---

## Reflection

**What surprised me about AI-assisted coding?**

It was surprisingly simple to get a working app up and running — much
faster than writing everything from scratch. But what also surprised me
was how much time I still spent communicating with the AI to get it to
match my actual vision. The first version was always close but never
exactly right. Small details — like the student messaging feature or
the way the budget bar calculated refunds — required multiple rounds of
back-and-forth before the output matched what I had in my head.

The biggest lesson was that the clearer and more specific my prompt was
upfront, the less time I spent fixing things afterward. If I could not
describe my constraint precisely, the AI could not build it precisely.

**Code section I can explain line by line:**

Here is the budget calculation from `app.py`:

```python
for o in orders:
    if o['status'] in ['Approved', 'Ordered', 'Delivered', 'Closed', 'Lost in Transit']:
        approved_spend += o['total']
    elif o['status'] == 'Pending Review':
        pending_spend += o['total']
    elif o['status'] == 'Returned/Refunded':
        refunded_amount += o['total']

remaining_budget = total_budget - approved_spend
```

This loop walks through every order Dorothy has in the system. For each
order, it checks the status and adds the order total to the correct
running bucket — approved spend, pending spend, or refunded amount.
After the loop finishes, the remaining budget is calculated by
subtracting only the approved spend from the total budget. Refunded
orders are tracked separately but do not reduce the remaining budget —
they are displayed as their own metric so Dorothy can see how much
money came back to the program.

**What I learned from the interview:**

Before talking to Dorothy, I would have built a simple order form and
called it done. The interview revealed that the real pain was not the
form itself — it was everything that happened after submission: the
approval cycle, the receipt reconciliation, the lost packages, and the
budget tracking. Without that conversation, I would have solved the
wrong problem.