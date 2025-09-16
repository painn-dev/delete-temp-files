import os
import ctypes
import sys

#Verify admin privilage 
def admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False
if not admin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
    sys.exit()

#Temp files from win+r temp
temp = r"C:\Windows\Temp" 
#Temp files from de win+r %temp%
temp2 = os.environ.get("TEMP")

def delete_temp_files (directory):
    for root,dirs ,files in os.walk(directory, topdown= False):
        for file in files:
            ruta=os.path.join(root, file)
            try:
                os.remove(ruta)
            except Exception as e:
                print(f"Could not delete {ruta}: {e}")
        for dir in dirs:
            ruta=os.path.join(root, dir)
            try:
                os.rmdir(ruta)
            except Exception as e:
                print(f"Could not delete {ruta}: {e}")

delete_temp_files(temp)
delete_temp_files(temp2)
input("Press Enter to leave...")
