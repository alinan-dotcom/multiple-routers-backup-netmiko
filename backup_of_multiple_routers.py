from netmiko import ConnectHandler
import threading
import getpass
from datetime import datetime

username=input("Enter your username: ")
password = getpass.getpass('Enter password: ')

def backup(router):
    connection = ConnectHandler(**router)
    print('Entering the enable mode...')
    connection.enable()

    output = connection.send_command('show run')

    prompt = connection.find_prompt()
    hostname = prompt[0:-1]

    now = datetime.now()
    year = now.year
    month = now.month
    day = now.day
    hour = now.hour
    minute = now.minute

    filename = f'{hostname}-{year}-{month}-{day}-{hour}-{minute}-backup.txt'
    with open(filename, 'w') as file:
        file.write(output)
        print(f'Backup of {hostname} completed successfully')
    print('#' * 30)
    connection.disconnect()

with open ('routers.txt') as f:
    devices = f.read().splitlines()

threads = list()


for router in devices:
    cisco_device = {
        "device_type": "cisco_ios",
        "host": router,
        "username": username,
        "password": password,
        "port": 22,
        'verbose': True
    }
    th = threading.Thread(target=backup, args=(cisco_device,))
    threads.append(th)

for th in threads:
    th.start()

for th in threads:
    th.join()

