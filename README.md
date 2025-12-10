🛡️ Secure Password Manager using Steganography

A secure desktop application that stores, encrypts, and retrieves passwords using image-based steganography.
This project provides a modern UI, password encryption, and safe credential management — all without exposing user data.

✨ Features
🔐 Master Password Authentication
🗝️ Add, View, Retrieve & Delete Stored Accounts
🖼️ Steganography Encryption – credentials hidden inside PNG/BMP images
🧠 Password Strength Checker
💾 Encrypted Image Download
🎨 Modern UI with Improved Font, Colors & Layout
🛡️ Secure Local Storage


📸 Application Screenshots
🔑 1. 
<img width="959" height="495" alt="Screenshot 2025-12-10 212411" src="https://github.com/user-attachments/assets/dda2a0eb-1fe9-43ad-80c3-bbf026f434ac" />
User login screen to access the secure password vault using a master password. Ensures only authorized users can enter the vault.

📝 2. 
<img width="959" height="495" alt="Screenshot 2025-12-10 212411" src="https://github.com/user-attachments/assets/e7db10f9-515e-4c5c-a33d-560b498553ca" />
New user registration interface where users create their master password. Includes password strength indicator.

🔄 3. 
<img width="955" height="496" alt="Screenshot 2025-12-10 212749" src="https://github.com/user-attachments/assets/9c7cd028-5cab-434e-98bd-627fe57dc80e" />
Account creation in progress while the system initializes secure storage.

🏠 4. 
<img width="949" height="492" alt="Screenshot 2025-12-10 212833" src="https://github.com/user-attachments/assets/6d7d3cef-2e3c-4b5b-b021-cb9a7d0ffc87" />
Main dashboard providing access to Add Account, Retrieve Account, Delete Account, and Settings.


➕ 5.

<img width="735" height="499" alt="Screenshot 2025-12-10 213100" src="https://github.com/user-attachments/assets/dd51f30d-985b-42d8-aee5-933177ba10e1" />
Add new platform credentials and select an image to embed hidden data using steganography.

✔️ 6. 

<img width="739" height="500" alt="Screenshot 2025-12-10 213155" src="https://github.com/user-attachments/assets/1d16c5d0-be09-4d1d-b422-9b2112a5bc01" />
Confirmation popup showing successfully encrypted credentials saved inside an image.


🔍 7. 

<img width="739" height="451" alt="Screenshot 2025-12-10 213440" src="https://github.com/user-attachments/assets/a8a74060-366b-40b2-868b-3b654c71c9bd" />
Upload an encrypted image to extract hidden credentials (platform, username, password).


🗑️ 8.

<img width="738" height="479" alt="Screenshot 2025-12-10 213535" src="https://github.com/user-attachments/assets/f4d73b08-7a0d-4aeb-abc6-061dcdeb3b3f" />
View and delete stored accounts from secure storage.

🛠️ How It Works (Steganography Overview)

The application hides encrypted credential data inside an image by modifying the least significant bits (LSB) of pixel values.
When retrieving, the system reads these bits, reconstructs the encrypted data, and decrypts it using the master password.

🧩 Tech Stack
Python
Tkinter – GUI
Pillow (PIL) – Image processing
Cryptography – AES encryption
Steganography Algorithm (Custom LSB Method)

📥 Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/secure-password-manager.git
cd secure-password-manager

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run the Application
python main.py

🧑‍💻 Usage Guide
Create a Master Account → Log In
Start the application → Create account → Log in using master password.
Add New Account
Fill platform, username, and password
Select a base image
Save → App generates an encrypted image containing your data
Retrieve Account
Upload the encrypted image
The app decrypts and displays your hidden credentials
Delete Account
Select any stored credential → Delete

🔒 Security Highlights
AES-based encryption
Steganography ensures hidden storage
Master password required for access
Local-only storage for maximum privacy

📌 Future Enhancements
Cloud backup with encryption
Biometric authentication
Support for multiple vaults

🧑‍🏫 Project Author
Sumanth PS
Maharaja Institute of Technology Thandavapura, Mysore
Mini Project: Secure Password Manager Using Steganography
