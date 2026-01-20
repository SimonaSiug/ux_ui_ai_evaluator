import sqlite3
from datetime import datetime
from typing import List, Dict, Optional
import pandas as pd
import os


class Database:
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            data_dir = "/app/data" if os.path.exists("/app/data") else "."
            os.makedirs(data_dir, exist_ok=True)
            db_path = os.path.join(data_dir, "evaluations.db")
        
        self.db_path = db_path
        
        db_exists = os.path.exists(self.db_path)
        if db_exists:
            print(f"Naudojama esama duomenų bazė: {self.db_path}")
        else:
            print(f"Kuriama nauja duomenų bazė: {self.db_path}")
        
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        print(f"[DEBUG] Inicializuojama DB: {self.db_path}")
        print(f"[DEBUG] DB failas egzistuoja: {os.path.exists(self.db_path)}")
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                role TEXT DEFAULT 'user',
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP,
                is_blacklisted INTEGER DEFAULT 0,
                blacklist_reason TEXT,
                blacklisted_at TIMESTAMP
            )
        """)
                
        import hashlib
        admin_email = "admin@app.com"
        admin_password = "admin123"
        admin_hash = hashlib.sha256(admin_password.encode()).hexdigest()
        
        cursor.execute("SELECT id FROM users WHERE email = ?", (admin_email,))
        existing_admin = cursor.fetchone()
        
        if not existing_admin:
            cursor.execute(
                "INSERT INTO users (email, password_hash, role) VALUES (?, ?, ?)",
                (admin_email, admin_hash, 'admin')
            )
            print(f"Sukurtas naujas admin vartotojas: {admin_email}")
            conn.commit()
        
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM user_evaluations")
        eval_count = cursor.fetchone()[0]
        
        print(f"Duomenų bazė inicializuota: {user_count} vartotojų, {eval_count} vertinimų")
        
        conn.close()
    
    def register_user(self, email: str, password_hash: str) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (email, password_hash, role) VALUES (?, ?, 'user')",
                (email, password_hash)
            )
            conn.commit()
            conn.close()
            print(f"Naujas vartotojas užregistruotas: {email}")
            return True
        except sqlite3.IntegrityError:
            print(f"Vartotojas jau egzistuoja: {email}")
            return False
        except Exception as e:
            print(f"Klaida registruojant vartotoją: {e}")
            return False
    
    def get_user_by_email(self, email: str) -> Optional[Dict]:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, email, password_hash, role, is_blacklisted, blacklist_reason FROM users WHERE email = ?",
                (email,)
            )
            user = cursor.fetchone()
            conn.close()
            
            if user:
                return {
                    'id': user[0],
                    'email': user[1],
                    'password_hash': user[2],
                    'role': user[3],
                    'is_blacklisted': user[4],
                    'blacklist_reason': user[5]
                }
            return None
        except Exception as e:
            print(f"Klaida gaunant vartotoją: {e}")
            return None
    
    def update_last_login(self, user_id: int):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE users SET last_login = ? WHERE id = ?",
                (datetime.now().isoformat(), user_id)
            )
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Klaida atnaujinant last_login: {e}")
    
    def save_evaluation(self, evaluation: Dict, user_id: Optional[int] = None) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO user_evaluations 
                (user_id, image_name, custom_question, model, result, overall_score, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                user_id,
                evaluation.get('image_name'),
                evaluation.get('custom_question'),
                evaluation.get('model'),
                evaluation.get('result'),
                evaluation.get('overall_score'),
                evaluation.get('timestamp', datetime.now().isoformat())
            ))
            
            conn.commit()
            conn.close()
            print(f"Vertinimas išsaugotas vartotojui ID={user_id}")
            return True
        except Exception as e:
            print(f"Klaida išsaugant vertinimą: {e}")
            return False
    
    def get_user_evaluations(self, user_id: int) -> List[Dict]:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, image_name, custom_question, model, result, overall_score, created_at
                FROM user_evaluations
                WHERE user_id = ?
                ORDER BY created_at DESC
            """, (user_id,))
            
            evaluations = []
            for row in cursor.fetchall():
                evaluations.append({
                    'id': row[0],
                    'image_name': row[1],
                    'custom_question': row[2],
                    'model': row[3],
                    'result': row[4],
                    'overall_score': row[5],
                    'created_at': row[6]
                })
            
            conn.close()
            return evaluations
        except Exception as e:
            print(f"Klaida gaunant vartotojo vertinimus: {e}")
            return []
    
    def delete_user_evaluation(self, evaluation_id: int, user_id: int) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM user_evaluations WHERE id = ? AND user_id = ?",
                (evaluation_id, user_id)
            )
            conn.commit()
            deleted = cursor.rowcount > 0
            conn.close()
            return deleted
        except Exception as e:
            print(f"Klaida trinant vertinimą: {e}")
            return False
    
    def clear_user_evaluations(self, user_id: int) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM user_evaluations WHERE user_id = ?", (user_id,))
            conn.commit()
            conn.close()
            print(f"Vartotojo ID={user_id} vertinimai išvalyti")
            return True
        except Exception as e:
            print(f"Klaida išvalant vartotojo vertinimus: {e}")
            return False
    
    def get_all_evaluations_admin(self) -> pd.DataFrame:
        conn = self.get_connection()
        query = """
            SELECT ue.*, u.email 
            FROM user_evaluations ue
            LEFT JOIN users u ON ue.user_id = u.id
            ORDER BY ue.created_at DESC
        """
        try:
            df = pd.read_sql_query(query, conn)
            conn.close()
            return df
        except Exception as e:
            print(f"Klaida gaunant vertinimus: {e}")
            conn.close()
            return pd.DataFrame()
    
    def clear_all_user_evaluations(self) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM user_evaluations")
            conn.commit()
            conn.close()
            print("Visi vertinimai išvalyti")
            return True
        except Exception as e:
            print(f"Klaida išvalant: {e}")
            return False
    
    def get_statistics(self, user_id: Optional[int] = None) -> Dict:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            if user_id:
                cursor.execute(
                    "SELECT COUNT(*) FROM user_evaluations WHERE user_id = ?",
                    (user_id,)
                )
                total = cursor.fetchone()[0]
                
                cursor.execute("""
                    SELECT AVG(overall_score), MAX(overall_score), MIN(overall_score)
                    FROM user_evaluations
                    WHERE user_id = ? AND overall_score IS NOT NULL
                """, (user_id,))
                scores = cursor.fetchone()
                
                cursor.execute("""
                    SELECT model, COUNT(*) as count
                    FROM user_evaluations
                    WHERE user_id = ?
                    GROUP BY model
                    ORDER BY count DESC
                """, (user_id,))
                models = {row[0]: row[1] for row in cursor.fetchall()}
            else:
                cursor.execute("SELECT COUNT(*) FROM user_evaluations")
                total = cursor.fetchone()[0]
                
                cursor.execute("""
                    SELECT AVG(overall_score), MAX(overall_score), MIN(overall_score)
                    FROM user_evaluations
                    WHERE overall_score IS NOT NULL
                """)
                scores = cursor.fetchone()
                
                cursor.execute("""
                    SELECT model, COUNT(*) as count
                    FROM user_evaluations
                    GROUP BY model
                    ORDER BY count DESC
                """)
                models = {row[0]: row[1] for row in cursor.fetchall()}
            
            conn.close()
            
            return {
                'total_evaluations': total,
                'avg_score': round(scores[0], 1) if scores[0] else 0,
                'best_score': scores[1] if scores[1] else 0,
                'worst_score': scores[2] if scores[2] else 0,
                'models_used': models
            }
        except Exception as e:
            print(f"Klaida gaunant statistiką: {e}")
            return {
                'total_evaluations': 0,
                'avg_score': 0,
                'best_score': 0,
                'worst_score': 0,
                'models_used': {}
            }
    
    def export_to_csv(self, user_id: Optional[int] = None, filename: str = "evaluations_export.csv") -> bool:
        try:
            if user_id:
                conn = self.get_connection()
                df = pd.read_sql_query(
                    "SELECT * FROM user_evaluations WHERE user_id = ? ORDER BY created_at DESC",
                    conn,
                    params=(user_id,)
                )
                conn.close()
            else:
                df = self.get_all_evaluations_admin()
            
            if not df.empty:
                df.to_csv(filename, index=False, encoding='utf-8-sig')
                return True
            return False
        except Exception as e:
            print(f"Klaida eksportuojant į CSV: {e}")
            return False
    
    def export_to_excel(self, user_id: Optional[int] = None, filename: str = "evaluations_export.xlsx") -> bool:
        try:
            if user_id:
                conn = self.get_connection()
                df = pd.read_sql_query(
                    "SELECT * FROM user_evaluations WHERE user_id = ? ORDER BY created_at DESC",
                    conn,
                    params=(user_id,)
                )
                conn.close()
            else:
                df = self.get_all_evaluations_admin()
            
            if not df.empty:
                df.to_excel(filename, index=False, engine='openpyxl')
                return True
            return False
        except Exception as e:
            print(f"Klaida eksportuojant į Excel: {e}")
            return False
    
    def get_system_statistics(self) -> Dict:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE is_blacklisted = 0")
            active_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users WHERE is_blacklisted = 1")
            blocked_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM user_evaluations")
            total_evaluations = cursor.fetchone()[0]
            
            cursor.execute("""
                SELECT AVG(overall_score), MAX(overall_score), MIN(overall_score)
                FROM user_evaluations
                WHERE overall_score IS NOT NULL
            """)
            scores = cursor.fetchone()
            
            cursor.execute("""
                SELECT model, COUNT(*) as count
                FROM user_evaluations
                GROUP BY model
                ORDER BY count DESC
            """)
            models = {row[0]: row[1] for row in cursor.fetchall()}
            
            today = datetime.now().date().isoformat()
            cursor.execute("""
                SELECT COUNT(*) FROM user_evaluations
                WHERE DATE(created_at) = ?
            """, (today,))
            today_evaluations = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'total_users': total_users,
                'active_users': active_users,
                'blocked_users': blocked_users,
                'total_evaluations': total_evaluations,
                'avg_score': round(scores[0], 1) if scores[0] else 0,
                'best_score': scores[1] if scores[1] else 0,
                'worst_score': scores[2] if scores[2] else 0,
                'models_used': models,
                'today_evaluations': today_evaluations
            }
        except Exception as e:
            print(f"Klaida gaunant sistemos statistiką: {e}")
            return {
                'total_users': 0,
                'active_users': 0,
                'blocked_users': 0,
                'total_evaluations': 0,
                'avg_score': 0,
                'best_score': 0,
                'worst_score': 0,
                'models_used': {},
                'today_evaluations': 0
            }
    
    def get_all_users(self) -> List[Dict]:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, email, role, created_at, last_login, is_blacklisted, blacklist_reason,
                       (SELECT COUNT(*) FROM user_evaluations WHERE user_id = users.id) as eval_count
                FROM users
                ORDER BY created_at DESC
            """)
            
            users = []
            for row in cursor.fetchall():
                users.append({
                    'id': row[0],
                    'email': row[1],
                    'role': row[2],
                    'created_at': row[3],
                    'last_login': row[4],
                    'is_blacklisted': row[5],
                    'blacklist_reason': row[6],
                    'eval_count': row[7]
                })
            
            conn.close()
            return users
        except Exception as e:
            print(f"Klaida gaunant vartotojus: {e}")
            return []
    
    def block_user(self, user_id: int, reason: str) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE users
                SET is_blacklisted = 1, blacklist_reason = ?, blacklisted_at = ?
                WHERE id = ?
            """, (reason, datetime.now().isoformat(), user_id))
            conn.commit()
            conn.close()
            print(f"Vartotojas ID={user_id} užblokuotas")
            return True
        except Exception as e:
            print(f"Klaida blokuojant vartotoją: {e}")
            return False
    
    def unblock_user(self, user_id: int) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE users
                SET is_blacklisted = 0, blacklist_reason = NULL, blacklisted_at = NULL
                WHERE id = ?
            """, (user_id,))
            conn.commit()
            conn.close()
            print(f"Vartotojas ID={user_id} atblokuotas")
            return True
        except Exception as e:
            print(f"Klaida atblokuojant vartotoją: {e}")
            return False
    
    def delete_user(self, user_id: int) -> bool:
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("SELECT role FROM users WHERE id = ?", (user_id,))
            user = cursor.fetchone()
            if user and user[0] == 'admin':
                print("Negalima istrinti admin paskyros")
                conn.close()
                return False
            
            cursor.execute("DELETE FROM user_evaluations WHERE user_id = ?", (user_id,))
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            
            conn.commit()
            conn.close()
            print(f"Vartotojas ID={user_id} ištrintas")
            return True
        except Exception as e:
            print(f"Klaida trinant vartotoją: {e}")
            return False


db = Database()