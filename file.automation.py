import os 
import csv
import shutil

LOG_FILE ='process_log.txt'
DATA_FILE ='user_data.csv'
BACKUP_DIR ='backup_folder'
RENAMED_LOG ='final_process_log.txt'

def setup_envorniment():
    print("--- Setting up envorniment ---")
    for f in [LOG_FILE, DATA_FILE, RENAMED_LOG]:
        if os.path.exists(f):
            try:
                os.remove(f)
            except Exception as e:
                print(f"Could not remove file {f}: {e}")
                
    if os.path.exists(BACKUP_DIR):
        try:
            shutil.rmtree(BACKUP_DIR)
        except PermissionError:
            print(f"[Warning] Permission denied while clearing '{BACKUP_DIR}'. Proceeding anyway.")

def demonstrate_file_handling():
    print("\n--- Starting File Handling Operations ---")
    
    try:
        with open(LOG_FILE, "w", encoding="utf-8") as txt_file:
            txt_file.write("Initialization: Process started.\n")
            txt_file.write("Status: Fetching user metrics.\n")
        print(f"[Success] Created and wrote to plain text file: '{LOG_FILE}'")
    except IOError as e:
        print(f"[Error] Failed to write text file: {e}")        
    try:
        sample_data = [
            ['ID', 'Name', 'Role'],
            ['101', 'Nihal', 'Admin'],
            ['101', 'Rahul', 'Manager'],
            ['101', 'Suresh', 'Devloper']
            
        ]
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerows(sample_data)
        print(f"[Sucess] created and populated CSV file: '{DATA_FILE}'")
    except IOError as e:
        print(f"[Error] Failed to write CSV file: {e}")

    try:
        print(f"\nReading data back from '{DATA_FILE}':")
        
        with open(DATA_FILE, "r", encoding="utf-8") as csv_file:
            reader = csv.reader(csv_file)
            next(reader) 
            
            with open(LOG_FILE, "a", encoding="utf-8") as txt_file:
                for row in reader:
                    user_info = f"Processed User {row[0]}: {row[1]} ({row[2]})\n"
                    print(f"  -> {user_info.strip()}")
                    txt_file.write(user_info)
                    
        print(f"[Sucess] Appended processed CSV data to '{LOG_FILE}'")
    except FileNotFoundError:
        print(f"[Error] Could not find critical data file: {DATA_FILE}")
    except Exception as e:
        print(f"[Unexpected Error] {e}")
        
def demonstrate_automation():
    print("\n--- Starting file automation operations ---")
    
    try:
        if os.path.exists(LOG_FILE):
            os.rename(LOG_FILE , RENAMED_LOG)
            print(f"[Sucess] renamed '{LOG_FILE}' to '{RENAMED_LOG}'")
        else:
            raise FileNotFoundError(f"'{LOG_FILE}' does not exist to be renamed")
    except FileNotFoundError as e:
        print(f"[Error] rename failed: {e}")
        
    try:
        os.makedirs(BACKUP_DIR , exist_ok=True)
        print(f"[Sucess] created directory : '{BACKUP_DIR}/'")
        
        destination_path = os.path.join(BACKUP_DIR , RENAMED_LOG)
        shutil.move(RENAMED_LOG , destination_path)
        print(f"[Sucess] moved '{RENAMED_LOG}' into '{destination_path}'")
    except Exception as e:
        print(f"[Error] failed directory automation or file migration: {e}")
        
    print("\n--- Starting cleanup automation ---")
    
    try:
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
            print(f"[Sucess] deleted operational file: '{DATA_FILE}'")
            
        print("Attempting to delete a non-existent file to trigger catch rule...")
        os.remove("ghost_file.txt")
    except FileNotFoundError:
        print("[Caught exception] sucessfully caught a missing file error during cleanup. Script remains stable!")
    except PermissionError:
        print(f"[Error] system denied permission to delete the request asset.")
        
if __name__=="__main__":
    setup_envorniment()
    demonstrate_file_handling()
    demonstrate_automation()
    print("\n--- Script execution finished ---")
            
        
        
       
            