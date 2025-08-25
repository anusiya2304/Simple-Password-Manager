import base64

# Encode password (simple encryption)
def encrypt(password):
    return base64.b64encode(password.encode()).decode()

# Decode password
def decrypt(encoded_password):
    return base64.b64decode(encoded_password.encode()).decode()

# Save credentials to file
def save_credentials(website, username, password):
    with open("data.txt", "a") as file:
        encrypted_password = encrypt(password)
        file.write(f"{website} | {username} | {encrypted_password}\n")
    print("✅ Credentials saved successfully!")

# View all credentials
def view_credentials():
    try:
        with open("data.txt", "r") as file:
            for line in file.readlines():
                website, username, enc_pass = line.strip().split(" | ")
                print(f"🌐 Website: {website}")
                print(f"👤 Username: {username}")
                print(f"🔑 Password: {decrypt(enc_pass)}\n")
    except FileNotFoundError:
        print("❌ No data found. Add some credentials first.")

# Search by website
def search_credentials(website_query):
    try:
        with open("data.txt", "r") as file:
            found = False
            for line in file.readlines():
                website, username, enc_pass = line.strip().split(" | ")
                if website.lower() == website_query.lower():
                    print(f"\n🌐 Website: {website}")
                    print(f"👤 Username: {username}")
                    print(f"🔑 Password: {decrypt(enc_pass)}\n")
                    found = True
            if not found:
                print("🔍 No matching website found.")
    except FileNotFoundError:
        print("❌ No data found.")

# Main menu
def main():
    while True:
        print("\n--- Password Manager ---")
        print("1. Add new credentials")
        print("2. View all credentials")
        print("3. Search by website")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            website = input("Enter website: ")
            username = input("Enter username/email: ")
            password = input("Enter password: ")
            save_credentials(website, username, password)
        elif choice == "2":
            view_credentials()
        elif choice == "3":
            website_query = input("Enter website to search: ")
            search_credentials(website_query)
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
