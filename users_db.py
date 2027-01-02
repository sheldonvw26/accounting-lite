import sqlite3
from user_model import User


def get_user_by_id(user_id):

    connection = sqlite3.connect("accounting.db")

    try:
        cursor = connection.cursor()

        cursor.execute(
        "SELECT id, full_name, email, password_hash, role, is_active FROM users WHERE id = ?",(user_id,)
        )

        user_data = cursor.fetchone()

        if user_data is not None:
            user = User(
                id = user_data[0],
                full_name = user_data[1],
                email = user_data[2],
                password_hash = user_data[3],
                role = user_data[4],
                active = user_data[5]
            )      
            return user

        else:
            return None
    
    finally:     
        connection.close()


def get_user_by_email(email):

    connection = sqlite3.connect("accounting.db")

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, full_name, email, password_hash, role, is_active FROM users WHERE email = ?",(email,)
        )

        user_data = cursor.fetchone()

        if user_data is not None:
            user = User(
                id = user_data[0],
                full_name = user_data[1],
                email = user_data[2],
                password_hash = user_data[3],
                role = user_data[4],
                active = user_data[5]
            )
            
            return user
        else:
            return None
        
    finally:
        connection.close()   
    



