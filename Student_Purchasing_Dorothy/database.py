import sqlite3
import datetime
import os

DB_PATH = "purchasing_app.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            team_member TEXT,
            cfo TEXT,
            supplier TEXT,
            item_name TEXT,
            quantity INTEGER,
            unit_price REAL,
            shipping_tax REAL,
            total REAL,
            purchase_link TEXT,
            notes TEXT,
            status TEXT,
            instructor_approved INTEGER
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_member TEXT,
            team TEXT,
            sender TEXT,
            message TEXT,
            timestamp TEXT,
            read_by_dorothy INTEGER,
            read_by_student INTEGER,
            thread_tag TEXT
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS budget (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_budget REAL
        )
    ''')
    
    # Initialize budget if empty
    c.execute('SELECT COUNT(*) FROM budget')
    if c.fetchone()[0] == 0:
        c.execute('INSERT INTO budget (total_budget) VALUES (?)', (10000.0,))
        
    conn.commit()
    conn.close()

# --- Budget ---
def get_budget():
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT total_budget FROM budget WHERE id = 1')
    budget = c.fetchone()[0]
    conn.close()
    return budget

def update_budget(new_budget):
    conn = get_connection()
    c = conn.cursor()
    c.execute('UPDATE budget SET total_budget = ? WHERE id = 1', (new_budget,))
    conn.commit()
    conn.close()

# --- Orders ---
def add_order(team_member, cfo, supplier, item_name, quantity, unit_price, shipping_tax, purchase_link, notes):
    conn = get_connection()
    c = conn.cursor()
    total = (quantity * unit_price) + shipping_tax
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('''
        INSERT INTO orders (date, team_member, cfo, supplier, item_name, quantity, unit_price, shipping_tax, total, purchase_link, notes, status, instructor_approved)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (date, team_member, cfo, supplier, item_name, quantity, unit_price, shipping_tax, total, purchase_link, notes, 'Pending Review', 0))
    conn.commit()
    conn.close()

def get_orders():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM orders ORDER BY id DESC')
    orders = [dict(row) for row in c.fetchall()]
    conn.close()
    return orders

def update_order_status(order_id, status):
    conn = get_connection()
    c = conn.cursor()
    c.execute('UPDATE orders SET status = ? WHERE id = ?', (status, order_id))
    conn.commit()
    conn.close()

def update_order_approval(order_id, approved):
    conn = get_connection()
    c = conn.cursor()
    c.execute('UPDATE orders SET instructor_approved = ? WHERE id = ?', (int(approved), order_id))
    conn.commit()
    conn.close()

# --- Messages ---
def add_message(team_member, team, sender, message, thread_tag=""):
    conn = get_connection()
    c = conn.cursor()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    read_by_dorothy = 1 if sender == 'Dorothy' else 0
    read_by_student = 1 if sender == 'Student' else 0
    c.execute('''
        INSERT INTO messages (team_member, team, sender, message, timestamp, read_by_dorothy, read_by_student, thread_tag)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (team_member, team, sender, message, timestamp, read_by_dorothy, read_by_student, thread_tag))
    conn.commit()
    conn.close()

def get_threads():
    conn = get_connection()
    c = conn.cursor()
    # Get unique combinations of team_member and team
    c.execute('SELECT DISTINCT team_member, team FROM messages')
    threads = c.fetchall()
    
    thread_data = []
    for member, team in threads:
        c.execute('''
            SELECT id, sender, message, timestamp, read_by_dorothy, thread_tag 
            FROM messages 
            WHERE team_member = ? AND team = ? 
            ORDER BY timestamp DESC
        ''', (member, team))
        msgs = c.fetchall()
        if msgs:
            latest_msg = msgs[0]
            unread_count = sum(1 for m in msgs if m[1] == 'Student' and m[4] == 0)
            tag = next((m[5] for m in msgs if m[5]), "")
            
            thread_data.append({
                'team_member': member,
                'team': team,
                'latest_message': latest_msg[2],
                'timestamp': latest_msg[3],
                'unread_count': unread_count,
                'tag': tag
            })
            
    conn.close()
    # Sort by timestamp descending
    return sorted(thread_data, key=lambda x: x['timestamp'], reverse=True)

def get_messages_for_thread(team_member, team):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('''
        SELECT * FROM messages 
        WHERE team_member = ? AND team = ? 
        ORDER BY timestamp ASC
    ''', (team_member, team))
    messages = [dict(row) for row in c.fetchall()]
    conn.close()
    return messages

def mark_thread_read_by_dorothy(team_member, team):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        UPDATE messages SET read_by_dorothy = 1 
        WHERE team_member = ? AND team = ? AND sender = 'Student'
    ''', (team_member, team))
    conn.commit()
    conn.close()

def mark_thread_read_by_student(team_member, team):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        UPDATE messages SET read_by_student = 1 
        WHERE team_member = ? AND team = ? AND sender = 'Dorothy'
    ''', (team_member, team))
    conn.commit()
    conn.close()

def update_thread_tag(team_member, team, tag):
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        UPDATE messages SET thread_tag = ? 
        WHERE team_member = ? AND team = ?
    ''', (tag, team_member, team))
    conn.commit()
    conn.close()

init_db()
