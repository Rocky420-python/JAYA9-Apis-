from pyfiglet import figlet_format #
import os 
from BOT_DATA.bot import save_token, load_token, check_username_, check_wallet, get_user_details, get_access_token, print_user_data, print_wallets
def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print(figlet_format("JAYA9", font="slant"))    
        print("+" * 50)
        print('\033[29;32m' + "Developed by: Rocky420-python" + '\033[0m')
        print('\033[29;94m' + "GitHub: https://github.com/Rocky420-python" + '\033[0m')
        print("+" * 50)

        print("1. Login JAYA9")
        print('2. Check Wallet')
        print('3. Get User Data')
        print("Select an option (1-3): ", end="")
        choice = input().strip()

        if choice == "1":
            username = input('\033[29;32m' + "Enter your JAYA9 username: " + '\033[0m').strip()
            password = input('\033[29;32m' + "Enter your JAYA9 password: " + '\033[0m').strip()
            if not username:
                print('\033[29;31m' + "Username cannot be empty." + '\033[0m')
                return
            if not password:
                print('\033[29;31m' + "Password cannot be empty." + '\033[0m')
                return
            print('\033[29;32m' + "Logging in..." + '\033[0m')
            access = get_access_token(username, password)
            if access and 'access_token' in access:
                token = access['access_token']
                save_token(username, token)
                print('\033[29;32m' + "Login successful! Access token saved." + '\033[0m')
                return
            else:
                print('\033[29;31m' + "Login failed. Please check your credentials." + '\033[0m')
                print("Response:", access)
                return
        elif choice == "2":
            username = input('\033[29;32m' + "Enter your JAYA9 username: " + '\033[0m').strip()
            if not username:
                print('\033[29;31m' + "Username cannot be empty." + '\033[0m')
                return
            token = load_token(username)
            if token:
                print('\033[29;32m' + "Checking wallet..." + '\033[0m')
                wallet_info = check_wallet(token)
                print_wallets(wallet_info)
                return
            else:
                print('\033[29;31m' + "No access token found for this username. Please login first." + '\033[0m')
                return
        elif choice == "3":
            username = input('\033[29;32m' + "Enter your JAYA9 username: " + '\033[0m').strip()
            if not username:
                print('\033[29;31m' + "Username cannot be empty." + '\033[0m')
                return
            token = load_token(username)
            if token:
                print('\033[29;32m' + "Getting user details..." + '\033[0m')
                user_data = get_user_details(token)
                print_user_data(user_data)
                return
            else:
                print('\033[29;31m' + "No access token found for this username. Please login first." + '\033[0m')
                return
            
        elif choice == "4":
            print('\033[29;32m' + "Exiting..." + '\033[0m')
            return
        else:
            
            print('\033[29;31m' + "Invalid option. Please select 1, 2, or 3." + '\033[0m')
            
if __name__ == "__main__":
    main()