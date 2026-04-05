import streamlit as st
import pandas as pd
import database as db

st.set_page_config(page_title="MSTI Purchasing App", layout="wide")

st.sidebar.title("Navigation")
view_mode = st.sidebar.radio("View as", ["Student Portal", "Coordinator Dashboard"])

def student_portal():
    st.title("Student Portal - Purchasing Form")
    
    st.header("1. Order Submission Form")
    st.write("Please fill out ALL fields below.")
    
    col1, col2 = st.columns(2)
    with col1:
        team_member = st.text_input("Team Member Name (Your Name)")
        cfo = st.text_input("CFO / Team Name")
        supplier = st.selectbox("Supplier", ["Amazon", "Non-Amazon"])
        item_name = st.text_input("Item Name")
        purchase_link = st.text_input("Purchase Link (URL)")
    with col2:
        quantity = st.number_input("Quantity", min_value=1, value=1, step=1)
        unit_price = st.number_input("Unit Price ($)", min_value=0.0, value=0.0, step=0.01)
        shipping_tax = st.number_input("Estimated Shipping & Taxes ($)", min_value=0.0, value=0.0, step=0.01)
        notes = st.text_area("Notes")
        
    running_total = (quantity * unit_price) + shipping_tax
    st.info(f"**Running Order Total:** ${running_total:,.2f}")
    
    if st.button("Submit Order", type="primary"):
        if not team_member or not cfo or not item_name or not purchase_link or not notes:
            st.error("Please fill out all required fields (Name, CFO, Item Name, Link, Notes).")
        else:
            db.add_order(team_member, cfo, supplier, item_name, quantity, unit_price, shipping_tax, purchase_link, notes)
            st.success("Order submitted successfully!")
            
    st.divider()
    
    st.header("2. Live Messaging & Support")
    st.write("Have a question or problem? Chat with Dorothy here.")
    
    msg_col1, msg_col2 = st.columns(2)
    with msg_col1:
        msg_name = st.text_input("Confirm Your Name for Chat", value=team_member)
    with msg_col2:
        msg_team = st.text_input("Confirm Your Team/CFO for Chat", value=cfo)
        
    if msg_name and msg_team:
        st.subheader(f"Conversation with Dorothy")
        
        # Mark as read
        db.mark_thread_read_by_student(msg_name, msg_team)
        
        # Display messages
        messages = db.get_messages_for_thread(msg_name, msg_team)
        
        chat_container = st.container(height=300)
        with chat_container:
            for m in messages:
                if m['sender'] == 'Student':
                    st.markdown(f"**You** ({m['timestamp']}): {m['message']}")
                else:
                    st.markdown(f"**Dorothy** ({m['timestamp']}): {m['message']}")
                    
        # Input new message
        new_msg = st.text_input("Type your message here...")
        if st.button("Send Message"):
            if new_msg:
                db.add_message(msg_name, msg_team, 'Student', new_msg)
                st.rerun()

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
    
    b_col1, b_col2, b_col3, b_col4, b_col5 = st.columns(5)
    b_col1.metric("Total Budget", f"${total_budget:,.2f}")
    b_col2.metric("Remaining Budget", f"${remaining_budget:,.2f}")
    b_col3.metric("Approved Spend", f"${approved_spend:,.2f}")
    b_col4.metric("Pending Spend", f"${pending_spend:,.2f}")
    b_col5.metric("Refunded Amount", f"${refunded_amount:,.2f}")
    
    with st.expander("Update Total Budget"):
        new_b = st.number_input("Set New Budget", value=total_budget)
        if st.button("Update Budget"):
            db.update_budget(new_b)
            st.rerun()
            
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
            m_team_member = st.text_input("Team Member Name")
            m_cfo = st.text_input("Team/CFO Name")
            m_supplier = st.selectbox("Supplier", ["Amazon", "Non-Amazon", "Other"])
            m_item_name = st.text_input("Item Name")
            m_quantity = st.number_input("Quantity", min_value=1, value=1)
            m_unit_price = st.number_input("Unit Price ($)", min_value=0.0, value=0.0)
            m_shipping = st.number_input("Shipping & Taxes ($)", min_value=0.0, value=0.0)
            m_link = st.text_input("Purchase Link")
            m_notes = st.text_area("Notes")
            submitted = st.form_submit_button("Add Order")
            if submitted:
                db.add_order(m_team_member, m_cfo, m_supplier, m_item_name, m_quantity, m_unit_price, m_shipping, m_link, m_notes)
                st.success("Manual order added.")
                st.rerun()

    st.divider()
    
    # -- Messages Inbox --
    st.header("Messages Inbox")
    threads = db.get_threads()
    
    if not threads:
        st.write("No messages yet.")
    else:
        # Layout: Sidebar-like thread selector, main area for chat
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
                format_func=lambda x: thread_options[x][2]
            )
            
        with msg_col2:
            if selected_thread is not None:
                sel_tm, sel_team, _ = thread_options[selected_thread]
                
                # Mark as read when selected
                db.mark_thread_read_by_dorothy(sel_tm, sel_team)
                
                st.subheader(f"Chat with {sel_tm} ({sel_team})")
                
                # Tagging
                current_tag = next((t['tag'] for t in threads if t['team_member'] == sel_tm and t['team'] == sel_team), "")
                new_tag = st.selectbox(
                    "Tag this thread:", 
                    ["", "Order Question", "Delivery Issue", "Return", "Lost Package", "Other"],
                    index=["", "Order Question", "Delivery Issue", "Return", "Lost Package", "Other"].index(current_tag) if current_tag else 0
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
                            
                # Reply
                reply_msg = st.text_input("Reply to student...", key=f"reply_{sel_tm}_{sel_team}")
                if st.button("Send Reply"):
                    if reply_msg:
                        db.add_message(sel_tm, sel_team, 'Dorothy', reply_msg, thread_tag=new_tag)
                        st.rerun()

if view_mode == "Student Portal":
    student_portal()
else:
    coordinator_dashboard()
