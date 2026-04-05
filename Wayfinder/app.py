"""
GIX New Student Guide — Streamlit FAQ for incoming students.
"""

from __future__ import annotations

from collections import defaultdict

import streamlit as st

CATEGORY_ORDER = [
    "Facilities",
    "Equipment",
    "Room Booking",
    "Printing",
    "Parking",
]

FAQ_DATA: list[dict[str, str | list[str]]] = [
    {
        "category": "Facilities",
        "question": "Where can I store my bike at GIX?",
        "answer": (
            "Outdoor bike racks are available near the main entrance. For covered or "
            "long-term storage, check with building operations for any designated indoor "
            "bike rooms or semester bike-locker programs. Always use a sturdy lock and "
            "register your bike if your program requires it. If racks are full, nearby "
            "campus racks on the UW Seattle side may be an option—confirm current policy "
            "with GIX student services."
        ),
        "tags": ["bike", "storage", "bicycle", "commute", "building"],
    },
    {
        "category": "Facilities",
        "question": "Where are quiet study spaces in the building?",
        "answer": (
            "Look for small focus rooms, library-adjacent seating, and low-traffic corners "
            "on upper floors. Many students use bookable small rooms for heads-down work; "
            "see the Room Booking section for reservations. Avoid open collaboration zones "
            "when you need silence. If noise is an issue, student services can often suggest "
            "alternate spots or after-hours options when the building allows."
        ),
        "tags": ["quiet", "study", "focus", "library", "spaces"],
    },
    {
        "category": "Facilities",
        "question": "What are typical building access hours for students?",
        "answer": (
            "Access is usually tied to your student ID card and the academic calendar. "
            "Weekday hours are broader than weekends; holidays may follow a reduced schedule. "
            "Check the official GIX building page or the announcement channel your cohort "
            "uses for the current term. After-hours access may require approval or "
            "sponsorship—do not tailgate or prop doors."
        ),
        "tags": ["access", "hours", "badge", "card", "security"],
    },
    {
        "category": "Facilities",
        "question": "Is there a makerspace and who can use it?",
        "answer": (
            "GIX hosts a makerspace for prototyping and hands-on coursework. Access is "
            "typically limited to enrolled students and staff after orientation and any "
            "required safety training. The space may close during maintenance or when "
            "unsupervised use is not permitted. Always follow posted rules, clean up your "
            "area, and return shared tools to their homes."
        ),
        "tags": ["makerspace", "prototyping", "lab", "access", "training"],
    },
    {
        "category": "Equipment",
        "question": "How do I get trained before using shop equipment?",
        "answer": (
            "Start with the mandatory makerspace or shop orientation offered at the start "
            "of the quarter. After that, sign up for tool-specific modules (e.g., 3D "
            "printing, laser cutting) before your first reservation. Training records are "
            "often kept in the booking system or a shared spreadsheet—complete all steps "
            "before asking staff to unlock advanced tools."
        ),
        "tags": ["training", "orientation", "safety", "makerspace", "onboarding"],
    },
    {
        "category": "Equipment",
        "question": "How do equipment loans and check-out work?",
        "answer": (
            "Course-related gear (cameras, kits, sensors, etc.) is usually checked out "
            "from a designated window or through an online form. You will need your "
            "student ID and may have to agree to return dates and replacement costs. "
            "Renewals depend on demand—return items on time so other teams are not "
            "blocked. Report damage immediately rather than at return time."
        ),
        "tags": ["equipment", "loan", "checkout", "kits", "return"],
    },
    {
        "category": "Equipment",
        "question": "How do I use the 3D printers?",
        "answer": (
            "Complete the 3D printing training module, then prepare a print file (often "
            ".stl or .3mf) sliced with approved software settings. Reserve a printer slot "
            "if required, load filament approved for that machine, and start your job "
            "under supervision until you are cleared for solo use. Never leave printers "
            "unattended until you understand failure modes (warping, spaghetti, thermal "
            "runaway). Remove prints and wipe the bed when finished."
        ),
        "tags": ["3D printing", "printer", "filament", "reservation", "prototype"],
    },
    {
        "category": "Equipment",
        "question": "What do I need to know about the laser cutters?",
        "answer": (
            "Laser cutters require separate certification from 3D printers. Only use "
            "approved materials (wrong plastics can release toxic fumes or catch fire). "
            "Vector files should follow the template from the shop lead; kerf and speed/"
            "power settings are material-specific. Never leave a job running unattended. "
            "Ventilation interlocks and fire protocols must be respected at all times."
        ),
        "tags": ["laser", "cutter", "vector", "materials", "safety"],
    },
    {
        "category": "Room Booking",
        "question": "How do I book a study or project room?",
        "answer": (
            "Use the official room-booking link shared in your cohort onboarding email "
            "(often a calendar or EMS-style system). Pick a duration that matches your "
            "actual need, add a clear meeting title, and invite teammates if the system "
            "supports it. Some rooms are first-come during open hours; bookable rooms "
            "may require 24-hour notice or staff approval for after-hours use."
        ),
        "tags": ["booking", "calendar", "study room", "team", "reservation"],
    },
    {
        "category": "Room Booking",
        "question": "Can I book rooms for interviews or external calls?",
        "answer": (
            "Many programs allow this if the room policy permits external guests and the "
            "time slot is not reserved for classes. Choose a room with good acoustics and "
            "a door. If food or A/V setup is needed, check whether the booking category "
            "allows it. Cancel early if your plans change so the slot returns to the pool."
        ),
        "tags": ["interview", "zoom", "external", "policy", "calendar"],
    },
    {
        "category": "Room Booking",
        "question": "What happens if I no-show or cancel late?",
        "answer": (
            "Repeated no-shows may lead to booking restrictions for high-demand rooms. "
            "Cancel as soon as you know you will not use the space—ideally more than a "
            "few hours ahead. If the system shows you as occupying a room, release it "
            "so night cleaning and other students are not impacted. Contact admin if "
            "the app glitches and you are wrongly flagged."
        ),
        "tags": ["cancellation", "no-show", "policy", "etiquette"],
    },
    {
        "category": "Printing",
        "question": "Is there free printing for students?",
        "answer": (
            "Many GIX programs include a modest free print quota for black-and-white "
            "academic work, credited per term on the follow-print queue or Pharos-style "
            "system. Color, large-format, and poster printing may be billed separately "
            "or require a different queue. Check your balance in the print client before "
            "sending a big job; duplex and draft quality stretch your quota."
        ),
        "tags": ["free printing", "quota", "black and white", "Pharos", "academic"],
    },
    {
        "category": "Printing",
        "question": "Where can I print posters or large-format work?",
        "answer": (
            "Large-format printers are often in a shared lab or print shop with staff "
            "hours. Export PDFs at the correct dimensions and embed fonts. Expect longer "
            "lead times during finals. If free quota does not cover posters, you may pay "
            "at the service counter or use an approved external vendor. Always proof a "
            "small test print when possible."
        ),
        "tags": ["poster", "large format", "plotter", "PDF", "finishing"],
    },
    {
        "category": "Printing",
        "question": "How do I install the campus print driver on my laptop?",
        "answer": (
            "Download the recommended print package from the IT knowledge base for your "
            "OS (Windows, macOS, or Linux instructions may differ). Install while on the "
            "campus network or VPN if required, then log in with your NetID when prompted. "
            "Send a test page to the follow-you queue and release it at a nearby copier. "
            "If jobs stall, clear the local queue and verify Wi-Fi versus wired connection."
        ),
        "tags": ["driver", "laptop", "NetID", "follow-me", "IT"],
    },
    {
        "category": "Parking",
        "question": "How do parking permits work for GIX students?",
        "answer": (
            "UW parking is zoned; the correct permit depends on which lot you use and "
            "whether you are full-time. Compare U-Pass (transit) versus parking if you "
            "only occasionally drive—many students save money with transit plus occasional "
            "daily parking. Purchase or waitlist through the transportation portal; display "
            "rules are strict and tickets are common during enforcement hours. Motorcycle "
            "and evening permits may have different rates."
        ),
        "tags": ["parking", "permit", "U-Pass", "UW", "transportation"],
    },
]


def faq_matches_query(faq: dict[str, str | list[str]], query: str) -> bool:
    q = query.strip().lower()
    if not q:
        return True
    question = str(faq["question"]).lower()
    answer = str(faq["answer"]).lower()
    if q in question or q in answer:
        return True
    tags = faq["tags"]
    assert isinstance(tags, list)
    return any(q in str(t).lower() for t in tags)


def main() -> None:
    st.set_page_config(
        page_title="GIX New Student Guide",
        page_icon="🧭",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    st.markdown(
        """
        <style>
        .block-container { padding-top: 1.25rem; max-width: 720px; }
        .guide-muted { color: #6b7280; font-size: 0.95rem; margin-top: -0.5rem; }
        .result-pill {
            display: inline-block;
            background: #f3f4f6;
            padding: 0.35rem 0.75rem;
            border-radius: 999px;
            font-size: 0.9rem;
            margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.title("GIX New Student Guide")
    st.markdown(
        '<p class="guide-muted">Quick answers about facilities, gear, rooms, printing, '
        "and parking—search below.</p>",
        unsafe_allow_html=True,
    )

    query = st.text_input(
        "Search questions, answers, or tags",
        placeholder="e.g. laser cutter, bike, printing quota…",
        label_visibility="collapsed",
    )

    filtered = [f for f in FAQ_DATA if faq_matches_query(f, query)]
    n = len(filtered)

    if query.strip():
        st.markdown(
            f'<p class="result-pill"><strong>{n}</strong> result{"s" if n != 1 else ""} '
            f'matching “{query.strip()}”</p>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<p class="result-pill"><strong>{n}</strong> FAQ{"s" if n != 1 else ""} '
            "shown — type to filter</p>",
            unsafe_allow_html=True,
        )

    if n == 0:
        st.info("No matches. Try a shorter word or a different topic.")
        return

    by_category: dict[str, list[dict[str, str | list[str]]]] = defaultdict(list)
    for faq in filtered:
        by_category[str(faq["category"])].append(faq)

    for category in CATEGORY_ORDER:
        items = by_category.get(category, [])
        if not items:
            continue
        st.subheader(category)
        for faq in items:
            tags = faq["tags"]
            assert isinstance(tags, list)
            tag_line = ", ".join(str(t) for t in tags)
            with st.expander(str(faq["question"]), expanded=False):
                st.markdown(str(faq["answer"]))
                st.caption(f"Tags: {tag_line}")


if __name__ == "__main__":
    main()
