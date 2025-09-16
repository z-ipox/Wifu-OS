import os
import sys
import subprocess
from sys import platform
import atexit

RED = '\033[91m'   
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
PURPLE = '\033[95m'
TURQUOISE = '\033[96m'
RES = '\033[0m'

colors = {
    "red": RED,
    "green": GREEN,
    "yellow": YELLOW,
    'blue': BLUE,
    'purple':PURPLE ,
    'turquoise':TURQUOISE ,
}

if os.name == 'nt':
    os.system('')

if platform == "win32":
    clear = "cls"
else:
    clear = "clear"

try:
    from pystyle import Colors, Colorate, Write, System, Center

except ModuleNotFoundError:
    print(f"{RED}[Error]{RES} :: 'pystyle' not found")
    ch = input(f"pip install pystyle? -> [{GREEN}y{RES}/{RED}n{RES}]: ").lower()
    if ch == 'y' or ch == 'д':
        print(f"{YELLOW}[???] Install pystyle...{RES}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pystyle"])
            input(f"{GREEN}[Done]{RES} -> [Press Enter to continue]")
            subprocess.Popen([sys.executable] + sys.argv)
            sys.exit()

        except subprocess.CalledProcessError:
            print(f"{RED}[Error]{RES} Pystyle could not be installed. Try it yourself:\n{YELLOW} pip install pystyle{RES}")
            sys.exit()
    else:
        print(f"{YELLOW}[???] pystyle not installed{RES}")
        input()
        sys.exit()


System.Size(100,30)
os.system(clear)

banner = '''
██╗    ██╗██╗███████╗██╗   ██╗       ██████╗ ███████╗
██║    ██║██║██╔════╝██║   ██║      ██╔═══██╗██╔════╝
██║ █╗ ██║██║█████╗  ██║   ██║█████╗██║   ██║███████╗
██║███╗██║██║██╔══╝  ██║   ██║╚════╝██║   ██║╚════██║
╚███╔███╔╝██║██║     ╚██████╔╝      ╚██████╔╝███████║
 ╚══╝╚══╝ ╚═╝╚═╝      ╚═════╝        ╚═════╝ ╚══════╝'''
banner2 = '''<====================[Wellcome]=====================>
                          
'''
cent_banner2 = Center.XCenter(banner2)
cent_banner = Center.XCenter(banner)
final_banner = Colorate.Horizontal(Colors.green_to_white, cent_banner)
final_banner2 = Colorate.Horizontal(Colors.rainbow, cent_banner2)
print(final_banner)
print(final_banner2)
  
dir = os.getcwd()
soufiw = dir.split(os.sep)
dirfin = soufiw[-1] 
if not "root" in dir:
    try:
        os.chdir("root")
    except FileNotFoundError:
        os.mkdir('root')
        os.chdir("root")
    except Exception as e:
        print(Colors.red, f"[Error] :: {e}")

main_path = os.path.abspath(os.getcwd())

def is_main_path(targ_path):
    main_dirs = main_path.split(os.sep)
    targ_dirs = targ_path.split(os.sep)
    m_index = -1
    t_index = -1
    if not "root" in targ_dirs:
        return False
    
    for index, value in enumerate(main_dirs):
        if value == "root":
            m_index = index
            break
    for index, value in enumerate(targ_dirs):
        if value == "root":
            t_index = index
            break
    if m_index == t_index:
        return True 

while True:
    dir = os.getcwd()
    soufiw = dir.split(os.sep)
    dirfin = soufiw[-1]
    if not "root" in dir:
        try:
            os.chdir(main_path)
            print(Colors.red, "[Error] :: You cannot go outside the 'root' directory")
            continue
        except Exception as e:
            print(Colors.red, f"[Error] :: {e}")

    cmd = Write.Input(" [Wifu-OS] -> ", Colors.green_to_white, interval=0.0025)
    args = cmd.split(' ')

    if args[0] == "help" or args[0] =='--help' or args[0] == '-h':
        print(Colorate.Horizontal(Colors.rainbow,''' [Commads]:
   ls - shows the contents of the current directory   
   cd - moves to the selected directory
   mkdir - create directory
   rmdir - delete directory
   echo - print
   run - runs scripts
   exit - exit lol
              
 [Colors] -> red, green, yellow, blue, purple, turquoise,
 [Example] -> echo --color/-c green Hello World
'''))

    elif args[0] == "ls":
        floders = os.listdir()
        if not floders:
            print(Colorate.Horizontal(Colors.rainbow, " [Wifu-OS] " + dirfin + " :: There's nothing here"))
        else:
            for i in floders:
                sii = " ~" + dirfin + "/" + i
                print(sii)

    elif args[0] == "cwd":
        vor = ' ~' + dir
        print(Colorate.Horizontal(Colors.rainbow, vor))

    elif args[0] == "cd":
        if len(args) < 2:
            print(Colors.red, "[Error] :: Not found second argument")
            continue
        else:
            if "/root/" in args[1]:
                if not is_main_path(args[1]):
                    print(Colors.red, "[Error] :: You cannot go outside the 'root' directory")
                    continue
            try:
                os.chdir(args[1])
            except Exception as e:
                print(Colors.red, f"[Error] :: {e}")
        
    elif args[0] == "mkdir":
        if not is_main_path(args[1]):
            print(Colors.red, "[Error] :: You cannot create folders outside the 'root' directory.")
            continue
        try:
            os.mkdir(args[1])
        except Exception as e:
            print(Colors.red, f"[Error] :: {e}")

    elif args[0] == "rmdir":
        if len(args) < 2:
            print(Colors.red, "[Error] :: Not found second argument")
            continue

        if not args[1] == main_path:
            if not is_main_path(args[1]):
                print(Colors.red, "[Error] :: You cannot delete folders outside the 'root' directory.")
                continue
            try:
                os.rmdir(args[1])
            except Exception as e:
                print(Colors.red, f"[Error] :: {e}")
        else:
            print(Colors.red, " " + args[1] +" - you cannot delete system folders")

    elif args[0] == "echo":
        if len(args) < 2:
            print(Colors.red, "[Error] :: Not found second argument")
            continue
        elif args[1] == "--color" or args[1] == '-c':
            msg = " ".join(args[3:])
            color = args[2].lower()
            if color in colors:
                color_code = colors[color]
                print(f"{color_code}{msg}{RES}")
            else:
                print(f"{msg}")
        else:
            msg = " ".join(args[1:])
            print(msg)
            
    elif args[0] == "exit":
        os.system(clear)
        end_banner = '''
    ██╗    ██╗██╗███████╗██╗   ██╗       ██████╗ ███████╗
    ██║    ██║██║██╔════╝██║   ██║      ██╔═══██╗██╔════╝
    ██║ █╗ ██║██║█████╗  ██║   ██║█████╗██║   ██║███████╗
    ██║███╗██║██║██╔══╝  ██║   ██║╚════╝██║   ██║╚════██║
    ╚███╔███╔╝██║██║     ╚██████╔╝      ╚██████╔╝███████║
     ╚══╝╚══╝ ╚═╝╚═╝      ╚═════╝        ╚═════╝ ╚══════╝         
    <=======================[Bye]=======================>  
              '''
        cent_banner3 = Center.XCenter(end_banner)
        final_banner3 = Colorate.Horizontal(Colors.rainbow, cent_banner3)
        print(final_banner3)
        break

    else:
        print(Colors.red, "[Error] :: Unknown")
        
