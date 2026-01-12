import shutil
import os
import logging


active_db_file = 'active.db'
backup_db_file = 'backup.db'

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

for db_file in [active_db_file, backup_db_file]:
    if not os.path.exists(db_file):
        logging.error(f"'{db_file}' does not exist. Exiting.")
        exit(1)

def backup_database():
    try:
        shutil.copyfile(active_db_file, backup_db_file)
        logging.info(f"Backup successful: {active_db_file} -> {backup_db_file}")
    except Exception as e:
        logging.error(f"Backup failed: {e}")

def restore_database():
    try:
        shutil.copyfile(backup_db_file, active_db_file)
        logging.info(f"Restore successful: {backup_db_file} -> {active_db_file}")
    except Exception as e:
        logging.error(f"Restore failed: {e}")

def main():
    print("1. Backup Database")
    print("2. Restore Database")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        backup_database()
    elif choice == "2":
        restore_database()
    elif choice == "3":
        print("Exiting...")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()