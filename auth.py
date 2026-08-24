import bcrypt
from config import get_connection


# ------------------ Register User ------------------
def register_user(full_name, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    # Check if email already exists
    cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
    user = cursor.fetchone()

    if user:
        conn.close()
        return False, "Email already exists!"

    # Hash Password
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    # Insert User
    cursor.execute(
        "INSERT INTO users(full_name,email,password) VALUES(%s,%s,%s)",
        (full_name, email, hashed_password.decode('utf-8'))
    )

    conn.commit()
    conn.close()

    return True, "Registration Successful"


# ------------------ Login User ------------------
def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, full_name, password FROM users WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        user_id, full_name, hashed_password = user

        if bcrypt.checkpw(
            password.encode('utf-8'),
            hashed_password.encode('utf-8')
        ):
            return True, {
                "id": user_id,
                "full_name": full_name
            }

    return False, "Invalid Email or Password"