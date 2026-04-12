import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import database as db
import json
import re
from datetime import datetime
from urllib.parse import urlparse

st.set_page_config(page_title="MSTI Purchasing App", layout="wide")

def validate_url(url):
    try:
        if not url:
            return False, "URL is required"
        url = url.strip()
        if len(url) > 2000:
            return False, "URL must be less than 2000 characters"
        url_pattern = re.compile(
            r'^https?://'
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'
            r'localhost|'
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
            r'(?::\d+)?'
            r'(?:/?|[/?]\S+)$', re.IGNORECASE)
        if not url_pattern.match(url):
            return False, "Please enter a valid URL starting with http:// or https://"
        return True, ""
    except Exception as e:
        return False, f"Invalid URL input: {e}"

def validate_required(value, field_name, max_length=500):
    try:
        if not value or not value.strip():
            return False, f"{field_name} is required"
        value = value.strip()
        if len(value) > max_length:
            return False, f"{field_name} must be less than {max_length} characters"
        return True, ""
    except Exception as e:
        return False, f"Invalid input for {field_name}: {e}"

def sanitize_text(value):
    try:
        if not value:
            return ""
        value = value.strip()
        value = re.sub(r'[<>]', '', value)
        return value[:5000]
    except Exception:
        return ""

st.sidebar.title("Navigation")
view_mode = st.sidebar.radio(
    "View as",
    ["Student Portal", "Coordinator Dashboard", "Tip Calculator"],
)


def _receipt_copy_button(text: str) -> None:
    """Copy plain text to the clipboard via a small HTML embed (Streamlit has no native copy API)."""
    payload = json.dumps(text)
    components.html(
        f"""
        <div style="font-family: system-ui, sans-serif;">
            <button id="cpy" type="button"
                style="padding: 0.45rem 1rem; border-radius: 6px; border: 1px solid #ccc;
                background: #f8f8f8; cursor: pointer; font-size: 14px;">
                Copy to Clipboard
            </button>
            <script>
            const payload = {payload};
            const btn = document.getElementById('cpy');
            btn.addEventListener('click', () => {{
                navigator.clipboard.writeText(payload).then(() => {{
                    const prev = btn.textContent;
                    btn.textContent = 'Copied!';
                    setTimeout(() => {{ btn.textContent = prev; }}, 2000);
                }}).catch(() => {{
                    btn.textContent = 'Copy failed';
                    setTimeout(() => {{ btn.textContent = 'Copy to Clipboard'; }}, 2000);
                }});
            }});
            </script>
        </div>
        """,
        height=52,
    )


def tip_calculator_page() -> None:
    st.title("Tip Calculator")

    c1, c2, c3 = st.columns(3)
    with c1:
        bill = st.number_input(
            "Bill amount ($)",
            min_value=0.0,
            value=50.0,
            step=0.01,
            format="%.2f",
        )
    with c2:
        tip_pct = st.number_input(
            "Tip (%)",
            min_value=0.0,
            max_value=100.0,
            value=18.0,
            step=0.5,
        )
    with c3:
        party = st.number_input(
            "People splitting the bill",
            min_value=1,
            value=2,
            step=1,
        )

    tip_amount = bill * (tip_pct / 100.0)
    total = bill + tip_amount
    per_person = total / party if party >= 1 else 0.0

    m1, m2, m3 = st.columns(3)
    m1.metric("Tip amount", f"${tip_amount:,.2f}")
    m2.metric("Total", f"${total:,.2f}")
    m3.metric("Per person", f"${per_person:,.2f}")

    st.subheader("Receipt Summary")

    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M:%S")

    def _amt(v: float) -> str:
        return f"${v:,.2f}"

    receipt_plain = "\n".join(
        [
            "        TIP RECEIPT",
            "    " + "-" * 30,
            f"    Date: {date_str}",
            "",
            f"    {'Bill amount':<20} {_amt(bill):>10}",
            f"    {f'Tip ({tip_pct:g}%)':<20} {_amt(tip_amount):>10}",
            "    " + "-" * 30,
            f"    {'TOTAL':<20} {_amt(total):>10}",
            f"    {f'Per person ({party})':<20} {_amt(per_person):>10}",
            "    " + "-" * 30,
            "         Thank you!",
        ]
    )

    receipt_html = (
        '<div style="'
        "background: linear-gradient(180deg, #faf8f4 0%, #f2efe8 100%);"
        "border: 1px solid #c8c4bc;"
        "box-shadow: 0 2px 10px rgba(0,0,0,0.12);"
        "border-radius: 2px;"
        "padding: 1.25rem 1.5rem;"
        "max-width: 22rem;"
        "font-family: ui-monospace, 'Cascadia Code', 'Courier New', monospace;"
        "font-size: 13px;"
        "line-height: 1.45;"
        "color: #222;"
        "white-space: pre-wrap;"
        '">'
        f"{receipt_plain.replace(chr(10), '<br>')}"
        "</div>"
    )
    st.markdown(receipt_html, unsafe_allow_html=True)
    _receipt_copy_button(receipt_plain)

def student_portal():
    st.title("Student Portal - Purchasing Form")
    
    st.header("1. Order Submission Form")
    st.write("Please fill out ALL fields below.")
    
    errors = []
    
    col1, col2 = st.columns(2)
    with col1:
        team_member = st.text_input("Team Member Name (Your Name)", max_chars=100)
        if team_member:
            valid, msg = validate_required(team_member, "Team Member Name", 100)
            if not valid:
                errors.append(msg)
                
        cfo = st.text_input("CFO / Team Name", max_chars=100)
        if cfo:
            valid, msg = validate_required(cfo, "CFO / Team Name", 100)
            if not valid:
                errors.append(msg)
                
        supplier = st.selectbox("Supplier", ["Amazon", "Non-Amazon"])
        item_name = st.text_input("Item Name", max_chars=200)
        if item_name:
            valid, msg = validate_required(item_name, "Item Name", 200)
            if not valid:
                errors.append(msg)
                
        purchase_link = st.text_input("Purchase Link (URL)", max_chars=2000)
        if purchase_link:
            valid, msg = validate_url(purchase_link)
            if not valid:
                errors.append(msg)
                
    with col2:
        quantity = st.number_input("Quantity", min_value=1, value=1, step=1, max_value=10000)
        unit_price = st.number_input("Unit Price ($)", min_value=0.0, value=0.0, step=0.01, max_value=999999.99)
        shipping_tax = st.number_input("Estimated Shipping & Taxes ($)", min_value=0.0, value=0.0, step=0.01, max_value=999999.99)
        notes = st.text_area("Notes", max_chars=2000)
        if notes:
            valid, msg = validate_required(notes, "Notes", 2000)
            if not valid:
                errors.append(msg)
        
    running_total = (quantity * unit_price) + shipping_tax
    st.info(f"**Running Order Total:** ${running_total:,.2f}")
    
    if errors:
        for e in errors:
            st.error(e)
    
    if st.button("Submit Order", type="primary"):
        errors = []
        
        valid, msg = validate_required(team_member, "Team Member Name", 100)
        if not valid: errors.append(msg)
        
        valid, msg = validate_required(cfo, "CFO / Team Name", 100)
        if not valid: errors.append(msg)
        
        valid, msg = validate_required(item_name, "Item Name", 200)
        if not valid: errors.append(msg)
        
        valid, msg = validate_url(purchase_link)
        if not valid: errors.append(msg)
        
        valid, msg = validate_required(notes, "Notes", 2000)
        if not valid: errors.append(msg)
        
        if errors:
            for e in errors:
                st.error(e)
        else:
            db.add_order(
                sanitize_text(team_member), 
                sanitize_text(cfo), 
                supplier, 
                sanitize_text(item_name), 
                int(quantity), 
                float(unit_price), 
                float(shipping_tax), 
                sanitize_text(purchase_link), 
                sanitize_text(notes)
            )
            st.success("Order submitted successfully!")
            
    st.divider()
    
    st.header("2. Live Messaging & Support")
    st.write("Have a question or problem? Chat with Dorothy here.")
    
    msg_col1, msg_col2 = st.columns(2)
    with msg_col1:
        msg_name = st.text_input("Confirm Your Name for Chat", value=team_member, max_chars=100)
    with msg_col2:
        msg_team = st.text_input("Confirm Your Team/CFO for Chat", value=cfo, max_chars=100)
        
    if msg_name and msg_team:
        valid_name, name_msg = validate_required(msg_name, "Your Name", 100)
        valid_team, team_msg = validate_required(msg_team, "Your Team", 100)
        
        if valid_name and valid_team:
            st.subheader(f"Conversation with Dorothy")
            
            db.mark_thread_read_by_student(msg_name, msg_team)
            
            messages = db.get_messages_for_thread(msg_name, msg_team)
            
            chat_container = st.container(height=300)
            with chat_container:
                for m in messages:
                    if m['sender'] == 'Student':
                        st.markdown(f"**You** ({m['timestamp']}): {m['message']}")
                    else:
                        st.markdown(f"**Dorothy** ({m['timestamp']}): {m['message']}")
                        
            new_msg = st.text_input("Type your message here...", max_chars=5000)
            if st.button("Send Message"):
                if new_msg and new_msg.strip():
                    if len(new_msg) > 5000:
                        st.error("Message must be less than 5000 characters")
                    else:
                        db.add_message(
                            sanitize_text(msg_name), 
                            sanitize_text(msg_team), 
                            'Student', 
                            sanitize_text(new_msg)
                        )
                        st.rerun()
                else:
                    st.warning("Please enter a message before sending")
        else:
            if not valid_name:
                st.error(name_msg)
            if not valid_team:
                st.error(team_msg)

def coordinator_dashboard():
    st.title("Coordinator Dashboard (Dorothy)")
    
    # -- Budget Summary --
    st.header("Budget Summary")
    orders = db.get_orders()
    
    total_budget = db.get_budget()
    
    approved_spend = 0.0
    pending_spend = 0.0
    refunded_amount = 0.0
    
    for o in orders:
        if o['status'] in ['Approved', 'Ordered', 'Delivered', 'Closed', 'Lost in Transit']:
            approved_spend += o['total']
        elif o['status'] == 'Pending Review':
            pending_spend += o['total']
        elif o['status'] == 'Returned/Refunded':
            refunded_amount += o['total']
            
    remaining_budget = total_budget - approved_spend

    if remaining_budget < 0:
        rem_box = (
            "background:linear-gradient(145deg,#fff7ed 0%,#ffedd5 100%);"
            "border:1px solid #fdba74;box-shadow:0 4px 14px rgba(234,88,12,0.15);"
        )
        rem_label = "#c2410c"
        rem_value = "#9a3412"
    else:
        rem_box = (
            "background:linear-gradient(145deg,#f0fdf4 0%,#dcfce7 100%);"
            "border:1px solid #86efac;box-shadow:0 4px 14px rgba(22,163,74,0.12);"
        )
        rem_label = "#15803d"
        rem_value = "#14532d"

    st.markdown(
        f"""
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-bottom:0.5rem;">
            <div style="background:linear-gradient(145deg,#eff6ff 0%,#dbeafe 100%);padding:1.35rem 1.5rem;border-radius:12px;border:1px solid #93c5fd;box-shadow:0 4px 14px rgba(37,99,235,0.12);">
                <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:0.08em;color:#1d4ed8;font-weight:700;">Total budget</div>
                <div style="font-size:2.1rem;font-weight:800;color:#1e3a8a;margin-top:0.4rem;line-height:1.2;">${total_budget:,.2f}</div>
            </div>
            <div style="{rem_box}padding:1.35rem 1.5rem;border-radius:12px;">
                <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:0.08em;color:{rem_label};font-weight:700;">Remaining budget</div>
                <div style="font-size:2.1rem;font-weight:800;color:{rem_value};margin-top:0.4rem;line-height:1.2;">${remaining_budget:,.2f}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Update Total Budget"):
        new_b = st.number_input("Set New Budget", value=total_budget, min_value=0.0, max_value=999999999.99)
        if st.button("Update Budget"):
            if new_b < 0:
                st.error("Budget cannot be negative")
            elif new_b > 999999999.99:
                st.error("Budget exceeds maximum allowed value")
            else:
                db.update_budget(float(new_b))
                st.rerun()

    st.caption("Spend & refund detail (from order statuses)")
    s_col1, s_col2, s_col3 = st.columns(3)
    s_col1.metric("Approved Spend", f"${approved_spend:,.2f}")
    s_col2.metric("Pending Spend", f"${pending_spend:,.2f}")
    s_col3.metric("Refunded Amount", f"${refunded_amount:,.2f}")

    st.divider()
    
    # -- Order Inbox --
    st.header("Order Inbox")
    
    # Filters
    f_col1, f_col2, f_col3 = st.columns(3)
    teams = list(set([o['cfo'] for o in orders]))
    suppliers = list(set([o['supplier'] for o in orders]))
    statuses = ["Pending Review", "Approved", "Ordered", "Delivered", "Closed", "Returned/Refunded", "Lost in Transit"]
    
    sel_teams = f_col1.multiselect("Filter by Team", teams, default=teams)
    sel_suppliers = f_col2.multiselect("Filter by Supplier", suppliers, default=suppliers)
    sel_statuses = f_col3.multiselect("Filter by Status", statuses, default=statuses)
    
    filtered_orders = [
        o for o in orders 
        if o['cfo'] in sel_teams and o['supplier'] in sel_suppliers and o['status'] in sel_statuses
    ]
    
    if filtered_orders:
        df = pd.DataFrame(filtered_orders)
        # Reorder columns for better view
        cols = ['id', 'date', 'team_member', 'cfo', 'item_name', 'supplier', 'qty', 'unit_price', 'shipping_tax', 'total', 'purchase_link', 'status', 'instructor_approved']
        
        # We need to format the dataframe for data_editor
        df_edit = df[['id', 'date', 'cfo', 'team_member', 'item_name', 'supplier', 'quantity', 'unit_price', 'shipping_tax', 'total', 'status', 'instructor_approved', 'purchase_link']].copy()
        
        # Convert instructor_approved to boolean
        df_edit['instructor_approved'] = df_edit['instructor_approved'].astype(bool)
        
        edited_df = st.data_editor(
            df_edit,
            column_config={
                "id": st.column_config.NumberColumn("ID", disabled=True),
                "date": st.column_config.TextColumn("Date", disabled=True),
                "cfo": st.column_config.TextColumn("Team", disabled=True),
                "team_member": st.column_config.TextColumn("Student", disabled=True),
                "item_name": st.column_config.TextColumn("Item", disabled=True),
                "supplier": st.column_config.TextColumn("Supplier", disabled=True),
                "quantity": st.column_config.NumberColumn("Qty", disabled=True),
                "unit_price": st.column_config.NumberColumn("Unit Price ($)", disabled=True),
                "shipping_tax": st.column_config.NumberColumn("Shipping ($)", disabled=True),
                "total": st.column_config.NumberColumn("Total ($)", disabled=True),
                "status": st.column_config.SelectboxColumn("Status", options=statuses, required=True),
                "instructor_approved": st.column_config.CheckboxColumn("Instructor Approved"),
                "purchase_link": st.column_config.LinkColumn("Link", disabled=True)
            },
            hide_index=True,
            key="order_editor"
        )
        
        # Detect changes and update DB
        if st.button("Save Changes to Orders"):
            # Compare edited_df with df_edit to find changes
            for index, row in edited_df.iterrows():
                original_row = df_edit.iloc[index]
                if row['status'] != original_row['status']:
                    db.update_order_status(row['id'], row['status'])
                if row['instructor_approved'] != original_row['instructor_approved']:
                    db.update_order_approval(row['id'], row['instructor_approved'])
            st.success("Orders updated successfully!")
            st.rerun()
            
    else:
        st.write("No orders match the current filters.")
        
    with st.expander("Manual Order Entry"):
        st.write("Add an order submitted outside the app.")
        with st.form("manual_order_form"):
            m_team_member = st.text_input("Team Member Name", max_chars=100)
            m_cfo = st.text_input("Team/CFO Name", max_chars=100)
            m_supplier = st.selectbox("Supplier", ["Amazon", "Non-Amazon", "Other"])
            m_item_name = st.text_input("Item Name", max_chars=200)
            m_quantity = st.number_input("Quantity", min_value=1, value=1, max_value=10000)
            m_unit_price = st.number_input("Unit Price ($)", min_value=0.0, value=0.0, max_value=999999.99)
            m_shipping = st.number_input("Shipping & Taxes ($)", min_value=0.0, value=0.0, max_value=999999.99)
            m_link = st.text_input("Purchase Link", max_chars=2000)
            m_notes = st.text_area("Notes", max_chars=2000)
            submitted = st.form_submit_button("Add Order")
            if submitted:
                errors = []
                
                valid, msg = validate_required(m_team_member, "Team Member Name", 100)
                if not valid: errors.append(msg)
                
                valid, msg = validate_required(m_cfo, "Team/CFO Name", 100)
                if not valid: errors.append(msg)
                
                valid, msg = validate_required(m_item_name, "Item Name", 200)
                if not valid: errors.append(msg)
                
                if m_link:
                    valid, msg = validate_url(m_link)
                    if not valid: errors.append(msg)
                
                if errors:
                    for e in errors:
                        st.error(e)
                else:
                    db.add_order(
                        sanitize_text(m_team_member),
                        sanitize_text(m_cfo),
                        m_supplier,
                        sanitize_text(m_item_name),
                        int(m_quantity),
                        float(m_unit_price),
                        float(m_shipping),
                        sanitize_text(m_link),
                        sanitize_text(m_notes)
                    )
                    st.success("Manual order added.")
                    st.rerun()

    st.divider()

    # -- Messages Inbox (standalone section) --
    st.header("Messages Inbox")
    st.caption("Student chat threads — separate from orders above.")

    with st.container(border=True):
        threads = db.get_threads()

        if not threads:
            st.write("No messages yet.")
        else:
            msg_col1, msg_col2 = st.columns([1, 2])

            with msg_col1:
                st.subheader("Student Threads")
                thread_options = []
                for t in threads:
                    flag = "🔴 " if t['unread_count'] > 0 else ""
                    label = f"{flag}{t['team_member']} ({t['team']})"
                    thread_options.append((t['team_member'], t['team'], label))

                selected_thread = st.radio(
                    "Select a thread:",
                    range(len(thread_options)),
                    format_func=lambda x: thread_options[x][2],
                )

            with msg_col2:
                if selected_thread is not None:
                    sel_tm, sel_team, _ = thread_options[selected_thread]

                    db.mark_thread_read_by_dorothy(sel_tm, sel_team)

                    st.subheader(f"Chat with {sel_tm} ({sel_team})")

                    current_tag = next(
                        (t['tag'] for t in threads if t['team_member'] == sel_tm and t['team'] == sel_team),
                        "",
                    )
                    new_tag = st.selectbox(
                        "Tag this thread:",
                        ["", "Order Question", "Delivery Issue", "Return", "Lost Package", "Other"],
                        index=["", "Order Question", "Delivery Issue", "Return", "Lost Package", "Other"].index(current_tag)
                        if current_tag
                        else 0,
                    )
                    if new_tag != current_tag:
                        db.update_thread_tag(sel_tm, sel_team, new_tag)

                    messages = db.get_messages_for_thread(sel_tm, sel_team)

                    chat_box = st.container(height=300)
                    with chat_box:
                        for m in messages:
                            if m['sender'] == 'Dorothy':
                                st.markdown(f"**You** ({m['timestamp']}): {m['message']}")
                            else:
                                st.markdown(f"**{m['team_member']}** ({m['timestamp']}): {m['message']}")

                    reply_msg = st.text_input("Reply to student...", key=f"reply_{sel_tm}_{sel_team}", max_chars=5000)
                    if st.button("Send Reply"):
                        if reply_msg and reply_msg.strip():
                            if len(reply_msg) > 5000:
                                st.error("Reply must be less than 5000 characters")
                            else:
                                db.add_message(
                                    sanitize_text(sel_tm),
                                    sanitize_text(sel_team),
                                    'Dorothy',
                                    sanitize_text(reply_msg),
                                    thread_tag=new_tag,
                                )
                                st.rerun()
                        else:
                            st.warning("Please enter a reply before sending")

if view_mode == "Student Portal":
    student_portal()
elif view_mode == "Coordinator Dashboard":
    coordinator_dashboard()
else:
    tip_calculator_page()
