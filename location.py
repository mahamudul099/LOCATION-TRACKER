import requests,os,time,sys

os.system("clear")

print("\n\n\n")

an = "\t\t\tSystem Loading......"
for ar in an:
    sys.stdout.write(ar)
    sys.stdout.flush()
    time.sleep(0.2)
time.sleep(1)
os.system("clear")
print("\n\n\n")    
ae = "  \t\t\tWelcome to my City\n"
for ar in ae:
    sys.stdout.write(ar)
    sys.stdout.flush()
    time.sleep(0.2)
you = input("\t\tYour Name : ")  
ao = "  \033[1;35mHey "+you+"\033[1;32m Be Ethical\033[0m" 

for ar in ao:
    sys.stdout.write(ar)
    sys.stdout.flush()
    time.sleep(0.2)
print("\n\n")
time.sleep(1)
os.system("clear")

print("""\n\t\t\t\t\t\t\t\033[1;34m
___  ___      _                               _       _ 
|  \\/  |     | |                             | |     | |
| .  . | __ _| |__   __ _ _ __ ___  _   _  __| |_   _| |
| |\\/| |/ _` | '_ \\ / _` | '_ ` _ \\| | | |/ _` | | | | |
| |  | | (_| | | | | (_| | | | | | | |_| | (_| | |_| | |
\\_|  |_/\\__,_|_| |_|\\__,_|_| |_| |_|\\__,_|\\__,_|\\__,_|_|\n
____________________/               \\_____________________
___________________/                 \\____________________\033[0m
                                                        
    \033[1;35mTools    : IP Location Tracker
    Facebook : Mahamudul Islam
    Linkedin : Mahamudul Islam
    Github   : mahamudul099\033[0m                                                    
\033[1;34m
    ___/\\__/\\________/\\__/\\___\033[0m                                                                                                                                                                                                                                                                       
""")
ip = input ("Tergate IP :")
req = requests.get("http://ip-api.com/json/" + ip)

txt = req.json()
print("\n\033[1;32m ..... IP Information .....\033[0m")
print(f"\033[1;34mIP Address   : \033[1;36m{txt['query']}\033[0m")
print(f"\033[1;34mCountry      : \033[1;36m{txt['country']} ({txt['countryCode']})\033[0m")
print(f"\033[1;34mRegion       : \033[1;36m{txt['regionName']} ({txt['region']})\033[0m")
print(f"\033[1;34mCity         : \033[1;36m{txt['city']}\033[0m")
print(f"\033[1;34mZIP Code     : \033[1;36m{txt['zip']}\033[0m")
print(f"\033[1;34mLatitude     : \033[1;36m{txt['lat']}\033[0m")
print(f"\033[1;34mLongitude    : \033[1;36m{txt['lon']}\033[0m")
print(f"\033[1;34mTimezone     : \033[1;36m{txt['timezone']}\033[0m")
print(f"\033[1;34mISP          : \033[1;36m{txt['isp']}\033[0m")
print(f"\033[1;34mOrganization : \033[1;36m{txt['org']}\033[0m")
print(f"\033[1;34mAS Info      : \033[1;36m{txt['as']}\033[0m")
print(f"\n\033[1;34mLive Location: \033[1;36mhttps://www.google.com/maps/search/?api=1&query={txt['lat']},{txt['lon']}\033[0m")