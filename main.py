import streamlit as st
import mysql.connector
from mysql.connector import Error

# Database connection details
host = 'localhost'
database = 'testdb'
user = 'testuser'
password = 'password'


def connect_to_mysql():
    """Connect to MySQL database"""
    try:
        connection = mysql.connector.connect(
            host=host,
            database=database,
            user=user,
            password=password
        )
        if connection.is_connected():
            return connection
    except Error as e:
        st.error(f"Error while connecting to MySQL: {e}")
        return None


def create_table_if_not_exists():
    """Create the 'users' table if it does not exist"""
    connection = connect_to_mysql()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255) NOT NULL
                );
            """)
            connection.commit()
            cursor.close()
        except Error as e:
            st.error(f"Error creating table: {e}")
        finally:
            connection.close()


def insert_data(name, email):
    """Insert data into the users table"""
    connection = connect_to_mysql()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("""
                INSERT INTO users (name, email)
                VALUES (%s, %s);
            """, (name, email))
            connection.commit()
            cursor.close()
            st.success("Data inserted successfully!")
        except Error as e:
            st.error(f"Error inserting data: {e}")
        finally:
            connection.close()


def fetch_data():
    """Fetch all data from the users table"""
    connection = connect_to_mysql()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM users;")
            result = cursor.fetchall()
            cursor.close()
            return result
        except Error as e:
            st.error(f"Error fetching data: {e}")
            return []
        finally:
            connection.close()


def update_data(user_id, name, email):
    """Update data in the users table"""
    connection = connect_to_mysql()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("""
                UPDATE users
                SET name = %s, email = %s
                WHERE id = %s;
            """, (name, email, user_id))
            connection.commit()
            cursor.close()
            st.success(f"User {user_id} updated successfully!")
        except Error as e:
            st.error(f"Error updating data: {e}")
        finally:
            connection.close()


def delete_data(user_id):
    """Delete data from the users table"""
    connection = connect_to_mysql()
    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM users WHERE id = %s;", (user_id,))
            connection.commit()
            cursor.close()
            st.success(f"User {user_id} deleted successfully!")
        except Error as e:
            st.error(f"Error deleting data: {e}")
        finally:
            connection.close()


# Streamlit UI
st.title("MySQL CRUD Operations with Streamlit")

# Ensure the table exists when the app starts
create_table_if_not_exists()

menu = ["Create", "Read", "Update", "Delete"]
choice = st.sidebar.selectbox("Select an operation", menu)

# CRUD Operations
if choice == "Create":
    st.subheader("Insert Data into the Users Table")
    name = st.text_input("Name")
    email = st.text_input("Email")

    if st.button("Insert Data"):
        if name and email:
            insert_data(name, email)
        else:
            st.error("Please fill both fields!")

elif choice == "Read":
    st.subheader("View Data from the Users Table")

    # Fetching and displaying the data
    result = fetch_data()
    if result:
        for row in result:
            st.write(f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]}")
    else:
        st.warning("No data found!")

elif choice == "Update":
    st.subheader("Update User Data")

    # Select the user to update
    user_id = st.number_input("Enter the User ID", min_value=1)
    name = st.text_input("New Name")
    email = st.text_input("New Email")

    if st.button("Update Data"):
        if name and email:
            update_data(user_id, name, email)
        else:
            st.error("Please provide both name and email to update!")

elif choice == "Delete":
    st.subheader("Delete User Data")

    user_id_to_delete = st.number_input("Enter User ID to delete", min_value=1)

    if st.button("Delete User"):
        delete_data(user_id_to_delete)
