import json
import os
import hashlib
from getpass import getpass

DB_FILE = "users.json"

def load_users():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r", encoding="utf-8") as f:
         return json.load(f)

def save_users(users):
    with open(DB_FILE, "W", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def hash_password(password: str) -> str:
            return hashlib.sha256(password.encode("utf-8")).hexdigest()
def register(users):
            username = input("اسم المستخدم :").strip()
            if not username:
                print("اسم المستخدم فاضي.")
                return
            if username in users:
                print("هذا المستخدم موجود .")
                return
            password = getpass("كلمة المرور : ")
            confirm = getpass("تأكيد كلمة المرور: ")
            if password != confirm:
                print("كلمات المرور غير متطابقة.")
                return
            
            users[username] = {"password_hash": hash_password(password)}
            save_users(users)
            print("تم التسجيل بنجاح. ")
    

def login(users):
                username = input("اسم المستخدم: ").strip()
                password = getpass("كلمة المرور: ")

                if username not in users:
                    print("المستخدم غير موجود.")
                    return False
                
                if users[username]["password_hash"] != hash_password(password):
                    print("كلمة المرور خطأ.")
                    return False
                
                print(f"أهلا {username}!")
                return True
            
def main():
                users = load_users()

                while True:
                    print("\n=== نظام تسجيل الدخول ===")
                    print("1) تسجيل جديد")
                    print("2) تسجيل دخول")
                    print("3) خروج")

                    choice = input("اختاري رقم: ").strip()

                if choice == "1":
                    register(users)
                    users = load_users()
                elif choice == "2":
                    login(users)
                elif choice == "3":
                    print("باي!")
                    return
                
                else:
                    print("اختيار غير صحيح .")

if __name__ == "__main__":
                        main()