import sqlite3

def connect():
    return sqlite3.connect("hostel.db")

def create_tables():
    con = connect()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS residents(
        id INTEGER PRIMARY KEY,
        name TEXT,
        phone TEXT,
        room INTEGER,
        fee_status TEXT DEFAULT 'Pending'
    )
    """)

    con.commit()
    con.close()

def add_resident(name, phone):
    con = connect()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO residents(name,phone) VALUES(?,?)",
        (name, phone)
    )

    con.commit()
    con.close()

def allot_room(rid, room):
    con = connect()
    cur = con.cursor()

    cur.execute(
        "SELECT room FROM residents WHERE id=?",
        (rid,)
    )
    resident = cur.fetchone()

    if resident is None:
        print("Resident not found")
    elif resident[0] is not None:
        print("Resident already has a room")
    else:
        cur.execute(
            "SELECT COUNT(*) FROM residents WHERE room=?",
            (room,)
        )
        count = cur.fetchone()[0]

        if count < 4:
            cur.execute(
                "UPDATE residents SET room=? WHERE id=?",
                (room, rid)
            )
            print("Room allotted successfully")
        else:
            print("Room is full")

    con.commit()
    con.close()

def mark_paid(rid):
    con = connect()
    cur = con.cursor()

    cur.execute(
        "UPDATE residents SET fee_status='Paid' WHERE id=?",
        (rid,)
    )

    if cur.rowcount:
        print("Fee marked as paid")
    else:
        print("Resident not found")

    con.commit()
    con.close()

def pending_fees():
    con = connect()
    cur = con.cursor()

    cur.execute(
        "SELECT id,name FROM residents WHERE fee_status='Pending'"
    )

    for row in cur.fetchall():
        print(row)

    con.close()

def list_residents():
    con = connect()
    cur = con.cursor()

    cur.execute("SELECT * FROM residents")

    for row in cur.fetchall():
        print(row)

    con.close()