import sqlite3
import hashlib
import re
from datetime import datetime


class AuthSystem:
    
    def __init__(self, db_path=None):
        if db_path is None:
            import os
            data_dir = "/app/data" if os.path.exists("/app/data") else "."
            os.makedirs(data_dir, exist_ok=True)
            db_path = os.path.join(data_dir, "evaluations.db")
        
        self.db_path = db_path
        print(f"Auth sistema naudoja: {self.db_path}")
        self.create_tables()
        self.create_default_admin()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def validate_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not email or not email.strip():
            return False, "El. paštas negali būti tuščias"
        
        email = email.strip().lower()
        
        if not re.match(pattern, email):
            return False, "Neteisingas el. pašto formatas"
        
        if email.startswith('@'):
            return False, "El. paštas negali prasidėti '@'"
        
        if email.endswith('@'):
            return False, "Trūksta domeno (pvz. @gmail.com)"
        

        if '@' not in email:
            return False, "El. paštas turi turėti '@' simbolį"
        
        if email.count('@') > 1:
            return False, "El. paštas negali turėti daugiau nei vieno '@'"
        
        parts = email.split('@')
        if len(parts[1]) < 3 or '.' not in parts[1]:
            return False, "Neteisingas domenas"
        
        return True, email
    
    def create_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        users_exists = cursor.fetchone() is not None
        
        if not users_exists:
            cursor.execute('''
                CREATE TABLE users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'user',
                    is_blacklisted INTEGER DEFAULT 0,
                    blacklist_reason TEXT,
                    blacklisted_at TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    last_login TEXT
                )
            ''')
            print("✓ users lentelė sukurta")
        else:
            cursor.execute("PRAGMA table_info(users)")
            columns = [col[1] for col in cursor.fetchall()]
            
            if 'is_blacklisted' not in columns:
                print("🔄 Pridedami blacklist stulpeliai...")
                cursor.execute("ALTER TABLE users ADD COLUMN is_blacklisted INTEGER DEFAULT 0")
                cursor.execute("ALTER TABLE users ADD COLUMN blacklist_reason TEXT")
                cursor.execute("ALTER TABLE users ADD COLUMN blacklisted_at TEXT")
                print("✓ Blacklist stulpeliai pridėti")
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='user_evaluations'")
        if not cursor.fetchone():
            cursor.execute('''
                CREATE TABLE user_evaluations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    image_name TEXT NOT NULL,
                    custom_question TEXT,
                    model TEXT NOT NULL,
                    overall_score REAL,
                    result TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            ''')
            print("✓ user_evaluations lentelė sukurta")
        
        conn.commit()
        conn.close()
    
    def create_default_admin(self):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'")
            admin_count = cursor.fetchone()[0]
            
            if admin_count == 0:
                password_hash = self.hash_password('admin123')
                cursor.execute(
                    "INSERT INTO users (email, password_hash, role) VALUES (?, ?, ?)",
                    ('admin@admin.com', password_hash, 'admin')
                )
                conn.commit()
                print("Sukurtas naujas admin: admin@admin.com")
            else:
                print(f"Admin vartotojai jau egzistuoja: {admin_count}")
            
            conn.close()
        except Exception as e:
            print(f"Admin kūrimo klaida: {e}")
    
    def is_blacklisted(self, email):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute(
                "SELECT is_blacklisted, blacklist_reason FROM users WHERE email = ?",
                (email.lower(),)
            )
            result = cursor.fetchone()
            conn.close()
            
            if result and result[0] == 1:
                return True, result[1] or "Paskyra užblokuota"
            return False, None
        except:
            return False, None
    
    def blacklist_user(self, user_id, reason):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE users 
                SET is_blacklisted = 1, 
                    blacklist_reason = ?,
                    blacklisted_at = ?
                WHERE id = ?
            ''', (reason, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user_id))
            
            conn.commit()
            conn.close()
            return True, "Vartotojas užblokuotas"
        except Exception as e:
            return False, f"Klaida: {str(e)}"
    
    def unblacklist_user(self, user_id):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE users 
                SET is_blacklisted = 0, 
                    blacklist_reason = NULL,
                    blacklisted_at = NULL
                WHERE id = ?
            ''', (user_id,))
            
            conn.commit()
            conn.close()
            return True, "Vartotojas atblokuotas"
        except Exception as e:
            return False, f"Klaida: {str(e)}"
    
    def register_user(self, email, password):
        try:
            is_valid, result = self.validate_email(email)
            if not is_valid:
                return False, result
            
            email = result
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
            if cursor.fetchone() is not None:
                conn.close()
                return False, "Šis el. paštas jau užimtas"
            
            
            password_hash = self.hash_password(password) # Naujas vartotojas
            cursor.execute(
                "INSERT INTO users (email, password_hash, role) VALUES (?, ?, ?)",
                (email, password_hash, 'user')
            )
            conn.commit()
            conn.close()
            
            return True, "Registracija sėkminga!"
        except Exception as e:
            return False, f"Klaida: {str(e)}"
    
    def login_user(self, email, password):
        try:
            is_valid, result = self.validate_email(email)
            if not is_valid:
                return False, result
            
            email = result
            is_blocked, reason = self.is_blacklisted(email)
            if is_blocked:
                return False, f"Paskyra užblokuota. Priežastis: {reason}"
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            password_hash = self.hash_password(password)
            cursor.execute(
                "SELECT id, email, role FROM users WHERE email = ? AND password_hash = ? AND is_blacklisted = 0",
                (email, password_hash)
            )
            
            user = cursor.fetchone()
            
            if user:
                cursor.execute(
                    "UPDATE users SET last_login = ? WHERE id = ?",
                    (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user[0])
                )
                conn.commit()
                conn.close()
                
                return True, {
                    'id': user[0],
                    'email': user[1],
                    'role': user[2]
                }
            else:
                conn.close()
                return False, "Neteisingas el. paštas arba slaptažodis"
        except Exception as e:
            return False, f"Klaida: {str(e)}"
    
    def get_all_users(self):
        """Gauti visus vartotojus (tik admin)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, email, role, created_at, last_login, is_blacklisted, blacklist_reason
            FROM users 
            ORDER BY created_at DESC
        """)
        
        users = cursor.fetchall()
        conn.close()
        
        return users
    
    def delete_user(self, user_id):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT role FROM users WHERE id = ?", (user_id,))
            user = cursor.fetchone()
            
            if user and user[0] == 'admin':
                conn.close()
                return False, "Negalima ištrinti admin vartotojo"
            
            cursor.execute("DELETE FROM user_evaluations WHERE user_id = ?", (user_id,))
            
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            
            conn.commit()
            conn.close()
            
            return True, "Vartotojas ištrintas"
        except Exception as e:
            return False, f"Klaida: {str(e)}"
    
    def get_user_evaluations(self, user_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT 
                id,
                user_id,
                created_at,
                image_name,
                custom_question,
                model,
                overall_score,
                result
            FROM user_evaluations 
            WHERE user_id = ? 
            ORDER BY created_at DESC
        """, (user_id,))
        
        evaluations = cursor.fetchall()
        conn.close()
        
        return evaluations
    
    def save_user_evaluation(self, user_id, evaluation_data):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO user_evaluations (
                    user_id, image_name, custom_question, 
                    model, overall_score, result, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                user_id,
                evaluation_data.get('image_name'),
                evaluation_data.get('custom_question'),
                evaluation_data.get('model'),
                evaluation_data.get('score') if evaluation_data.get('score') != 'N/A' else None,
                evaluation_data.get('result'),
                evaluation_data.get('timestamp')
            ))
            
            evaluation_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            print(f"Vertinimas issaugotas! ID: {evaluation_id}")
            return evaluation_id
        except Exception as e:
            print(f"Klaida saugant: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def clear_user_history(self, user_id):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM user_evaluations WHERE user_id = ?", (user_id,))
            conn.commit()
            conn.close()
            return True
        except:
            return False


auth = AuthSystem()