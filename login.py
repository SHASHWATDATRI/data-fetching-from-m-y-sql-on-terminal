import pymysql

# --- CONFIGURATION ---
# Apni MySQL details yahan likhein
DB_HOST = "localhost"
DB_USER = "root"      # Default 'root' hota hai
DB_PASS = ""          # Agar password hai toh yahan likhein, varna khali chhodein
DB_NAME = "logindata" # Jo database aapne phpMyAdmin mein banaya hai

# Admin Credentials
ADMIN_ID = "admin123"
ADMIN_PASS = "pass786"

def fetch_database_data():
    try:
        # Database se connect karna
        connection = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASS,
            database=DB_NAME
        )
        
        cursor = connection.cursor()
        
        # SQL Query chalana (Humne table ka naam 'users' rakha tha)
        cursor.execute("SELECT * FROM users")
        
        # Saara data nikalna
        rows = cursor.fetchall()
        
        print("\n" + "="*50)
        print(f"{'ID':<5} | {'NAME':<15} | {'EMAIL':<20} | {'STATUS':<10}")
        print("-" * 50)
        
        for row in rows:
            print(f"{row[0]:<5} | {row[1]:<15} | {row[2]:<20} | {row[3]:<10}")
            
        print("="*50 + "\n")
        
        connection.close()
        
    except Exception as e:
        print(f"Error: Database se connect nahi ho paya. {e}")

# --- MAIN PROGRAM ---
print("--- Admin Security System ---")
input_id = input("Enter Admin ID: ")
input_pass = input("Enter Admin Password: ")

if input_id == ADMIN_ID and input_pass == ADMIN_PASS:
    print("\n[✔] Access Granted! Data fetch ho raha hai...")
    fetch_database_data()
else:
    print("\n[✘] Access Denied! Galat ID ya Password.")