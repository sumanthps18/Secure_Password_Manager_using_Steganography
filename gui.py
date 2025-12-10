import tkinter as tk
from tkinter import ttk, messagebox, filedialog, font as tkfont
from steganography import encode_image, decode_image
from database import add_user, verify_login, add_account, get_accounts, delete_account
from utils import hash_password, password_strength, generate_recovery_phrase
import os


class PasswordManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Password Manager")
        self.current_user_id = None
        self.output_image_path = None
        
        # Set window size and center it
        window_width = 1000
        window_height = 700
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        center_x = int(screen_width/2 - window_width/2)
        center_y = int(screen_height/2 - window_height/2)
        self.root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
        self.root.minsize(900, 600)
        
        # Configure styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Colors
        self.bg_color = '#1a1a2e'
        self.card_bg = '#16213e'
        self.accent_color = '#0f3460'
        self.text_color = '#e6e6e6'
        self.entry_bg = '#2a2a4a'
        self.button_bg = '#4a4a8a'
        self.hover_color = '#5a5a9a'
        
        # Configure styles
        self.configure_styles()
        
        # Set window background
        self.root.configure(bg=self.bg_color)
        
        # Load and set app icon if available
        try:
            icon_path = os.path.join(os.path.dirname(__file__), 'icon.ico')
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except:
            pass
            
        self.build_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def configure_styles(self):
        """Configure all the ttk styles"""
        # Configure main styles
        self.style.configure('.', background=self.bg_color, foreground=self.text_color)
        
        # Frame style
        self.style.configure('Card.TFrame', background=self.card_bg, borderwidth=2, relief='raised', border=10)
        
        # Label styles
        self.style.configure('Title.TLabel', 
                           font=('Segoe UI', 24, 'bold'), 
                           background=self.card_bg,
                           foreground=self.text_color)
                            
        self.style.configure('Subtitle.TLabel', 
                           font=('Segoe UI', 12),
                           background=self.card_bg,
                           foreground='#a0a0a0')
                           
        self.style.configure('Normal.TLabel',
                           font=('Segoe UI', 11),
                           background=self.card_bg,
                           foreground=self.text_color)
        
        # Button styles
        self.style.configure('Accent.TButton',
                           font=('Segoe UI', 11, 'bold'),
                           background=self.button_bg,
                           foreground='white',
                           borderwidth=1,
                           focusthickness=3,
                           focuscolor='none',
                           padding=10,
                           relief='flat')
                           
        self.style.map('Accent.TButton',
                      background=[('active', self.hover_color), ('!disabled', self.button_bg)],
                      foreground=[('!disabled', 'white')])
        
        # Entry style
        self.style.configure('TEntry',
                           fieldbackground=self.entry_bg,
                           foreground=self.text_color,
                           insertcolor=self.text_color,
                           borderwidth=1,
                           relief='solid',
                           padding=5)
        
        # Treeview style
        self.style.configure('Treeview',
                           background=self.entry_bg,
                           foreground=self.text_color,
                           fieldbackground=self.entry_bg,
                           borderwidth=0)
                           
        self.style.map('Treeview',
                     background=[('selected', self.accent_color)],
                     foreground=[('selected', 'white')])

    def build_login_screen(self):
        self.clear_screen()
        
        # Main container
        container = ttk.Frame(self.root, style='Card.TFrame', padding=40)
        container.pack(expand=True, padx=20, pady=20)
        
        # Header
        ttk.Label(container, text="🔒 Secure Vault", style='Title.TLabel').pack(pady=(0, 10))
        ttk.Label(container, text="Sign in to your account", style='Subtitle.TLabel').pack(pady=(0, 30))
        
        # Form frame
        form_frame = ttk.Frame(container, style='Card.TFrame')
        form_frame.pack(fill='x', pady=10)
        
        # Username
        ttk.Label(form_frame, text="Username", style='Normal.TLabel').pack(anchor='w', pady=(10, 5), padx=10)
        username_entry = ttk.Entry(form_frame, width=30, style='TEntry')
        username_entry.pack(fill='x', padx=10, pady=(0, 15))
        
        # Password
        ttk.Label(form_frame, text="Password", style='Normal.TLabel').pack(anchor='w', pady=(5, 5), padx=10)
        password_entry = ttk.Entry(form_frame, width=30, show='*', style='TEntry')
        password_entry.pack(fill='x', padx=10, pady=(0, 25))
        
        # Buttons frame
        button_frame = ttk.Frame(container, style='Card.TFrame')
        button_frame.pack(fill='x', pady=10)
        
        def login_action():
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            if not username or not password:
                messagebox.showwarning("Input Error", "Please enter both username and password.")
                return
            
            # Show loading state
            login_btn.config(text="Signing in...", state='disabled')
            self.root.update()
            
            user_id = verify_login(username, password)
            if user_id:
                self.current_user_id = user_id
                login_btn.config(text="Success!")
                self.root.after(500, self.build_dashboard)
            else:
                login_btn.config(text="Sign In", state='normal')
                messagebox.showerror("Login Failed", "Invalid username or password.")
        
        # Login button
        login_btn = ttk.Button(button_frame, text="Sign In", 
                             command=login_action, 
                             style='Accent.TButton',
                             width=20)
        login_btn.pack(pady=5, fill='x')
        
        # Register link
        def switch_to_register():
            self.build_register_screen()
            
        register_btn = ttk.Button(button_frame, 
                                text="Create an account",
                                command=switch_to_register,
                                style='TButton')
        register_btn.pack(pady=10)
        
        # Focus the username field
        username_entry.focus_set()
        
        # Bind Enter key to login
        self.root.bind('<Return>', lambda e: login_action())

    def build_register_screen(self):
        self.clear_screen()
        
        # Main container
        container = ttk.Frame(self.root, style='Card.TFrame', padding=40)
        container.pack(expand=True, padx=20, pady=20)
        
        # Header
        ttk.Label(container, 
                 text="🔐 Create Account", 
                 style='Title.TLabel').pack(pady=(0, 10))
        ttk.Label(container, 
                 text="Create your secure password manager account", 
                 style='Subtitle.TLabel').pack(pady=(0, 30))
        
        # Form frame
        form_frame = ttk.Frame(container, style='Card.TFrame')
        form_frame.pack(fill='x', pady=10)
        
        # Username
        ttk.Label(form_frame, 
                 text="Username", 
                 style='Normal.TLabel').pack(anchor='w', pady=(10, 5), padx=10)
        username_entry = ttk.Entry(form_frame, width=30, style='TEntry')
        username_entry.pack(fill='x', padx=10, pady=(0, 15))
        
        # Password
        ttk.Label(form_frame, 
                 text="Master Password", 
                 style='Normal.TLabel').pack(anchor='w', pady=(5, 5), padx=10)
        
        # Password frame for show/hide toggle
        password_frame = ttk.Frame(form_frame, style='Card.TFrame')
        password_frame.pack(fill='x', padx=10, pady=(0, 5))
        
        password_entry = ttk.Entry(password_frame, width=28, show='•', style='TEntry')
        password_entry.pack(side='left', fill='x', expand=True)
        
        # Show/hide password button
        def toggle_password_visibility():
            if password_entry['show'] == '•':
                password_entry.config(show='')
                toggle_btn.config(text='👁️')
            else:
                password_entry.config(show='•')
                toggle_btn.config(text='👁️‍🗨️')
        
        toggle_btn = ttk.Button(password_frame, 
                              text='👁️‍🗨️',
                              style='TButton',
                              width=3,
                              command=toggle_password_visibility)
        toggle_btn.pack(side='right')
        
        # Password strength indicator
        strength_frame = ttk.Frame(form_frame, style='Card.TFrame')
        strength_frame.pack(fill='x', padx=10, pady=(5, 15))
        
        self.strength_bar = ttk.Progressbar(strength_frame, 
                                          orient='horizontal', 
                                          length=100, 
                                          mode='determinate')
        self.strength_bar.pack(side='left', fill='x', expand=True, padx=(0, 10))
        
        self.strength_label = ttk.Label(strength_frame, 
                                      text="", 
                                      style='Subtitle.TLabel',
                                      font=('Segoe UI', 9))
        self.strength_label.pack(side='right')
        
        # Update password strength in real-time
        def update_strength(event=None):
            password = password_entry.get()
            if not password:
                strength = 0
                strength_text = ""
            else:
                strength = password_strength(password)
                if strength == 0:
                    strength_text = "Very Weak"
                    color = '#ff4d4d'  # Red
                elif strength == 1:
                    strength_text = "Weak"
                    color = '#ff9933'  # Orange
                elif strength == 2:
                    strength_text = "Fair"
                    color = '#ffcc00'  # Yellow
                elif strength == 3:
                    strength_text = "Good"
                    color = '#99cc00'  # Light green
                else:
                    strength_text = "Strong"
                    color = '#33cc33'  # Green
                
                self.strength_label.config(text=strength_text, foreground=color)
                self.strength_bar['value'] = (strength + 1) * 20
                self.strength_bar['style'] = 'green.Horizontal.TProgressbar' if strength >= 3 else 'red.Horizontal.TProgressbar'
        
        password_entry.bind('<KeyRelease>', update_strength)
        
        # Terms and conditions
        terms_frame = ttk.Frame(form_frame, style='Card.TFrame')
        terms_frame.pack(fill='x', padx=10, pady=(10, 20))
        
        ttk.Label(terms_frame,
                 text="By creating an account, you agree to our Terms of Service\nand Privacy Policy",
                 style='Subtitle.TLabel',
                 font=('Segoe UI', 9),
                 justify='center').pack()
        
        # Buttons frame
        button_frame = ttk.Frame(container, style='Card.TFrame')
        button_frame.pack(fill='x', pady=10)
        
        def register_action():
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            
            if len(username) < 3:
                messagebox.showwarning("Username Error", "Username must be at least 3 characters.")
                return
                
            if password_strength(password) < 2:  # Require at least 'Fair' password
                messagebox.showwarning(
                    "Weak Password", 
                    "Please choose a stronger password.\n"
                    "• At least 8 characters\n"
                    "• Mix of upper and lower case\n"
                    "• Include numbers and symbols"
                )
                return
                
            # Show loading state
            register_btn.config(text="Creating Account...", state='disabled')
            self.root.update()
            
            hashed_pw = hash_password(password)
            recovery = generate_recovery_phrase()
            success = add_user(username, hashed_pw, recovery)
            
            if success:
                # Show recovery phrase in a modal dialog
                recovery_window = tk.Toplevel(self.root)
                recovery_window.title("Recovery Phrase")
                recovery_window.geometry("600x300")
                recovery_window.resizable(False, False)
                recovery_window.configure(bg=self.bg_color)
                
                # Center the window
                window_width = 600
                window_height = 300
                screen_width = recovery_window.winfo_screenwidth()
                screen_height = recovery_window.winfo_screenheight()
                center_x = int(screen_width/2 - window_width/2)
                center_y = int(screen_height/2 - window_height/2)
                recovery_window.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
                
                # Content
                ttk.Label(recovery_window, 
                         text="🔑 Save Your Recovery Phrase",
                         style='Title.TLabel',
                         font=('Segoe UI', 18, 'bold')).pack(pady=(20, 10))
                
                ttk.Label(recovery_window, 
                         text="Write this down and keep it in a safe place.\nYou'll need it if you forget your password.",
                         style='Subtitle.TLabel',
                         font=('Segoe UI', 11)).pack(pady=(0, 20))
                
                # Recovery phrase box
                recovery_frame = ttk.Frame(recovery_window, style='Card.TFrame')
                recovery_frame.pack(fill='x', padx=40, pady=10)
                
                ttk.Label(recovery_frame, 
                         text=recovery,
                         font=('Consolas', 14, 'bold'),
                         background=self.card_bg,
                         foreground='#4CAF50',
                         justify='center',
                         wraplength=500).pack(padx=20, pady=20)
                
                # Copy button
                def copy_to_clipboard():
                    self.root.clipboard_clear()
                    self.root.clipboard_append(recovery)
                    copy_btn.config(text="✓ Copied!")
                    self.root.after(2000, lambda: copy_btn.config(text="Copy to Clipboard"))
                
                copy_btn = ttk.Button(recovery_window,
                                    text="Copy to Clipboard",
                                    command=copy_to_clipboard,
                                    style='Accent.TButton')
                copy_btn.pack(pady=(10, 0))
                
                # Close button
                def close_recovery():
                    recovery_window.destroy()
                    self.build_login_screen()
                
                ttk.Button(recovery_window,
                          text="I've Saved My Recovery Phrase",
                          command=close_recovery,
                          style='Accent.TButton').pack(pady=20)
                
                recovery_window.grab_set()
                
            else:
                register_btn.config(text="Create Account", state='normal')
                messagebox.showerror("Registration Failed", 
                                   "Username already exists. Please choose a different username.")
        
        # Register button
        register_btn = ttk.Button(button_frame, 
                                text="Create Account",
                                command=register_action,
                                style='Accent.TButton')
        register_btn.pack(pady=5, fill='x')
        
        # Back to login
        def back_to_login():
            self.build_login_screen()
            
        ttk.Button(button_frame, 
                  text="← Back to Login", 
                  command=back_to_login,
                  style='TButton').pack(pady=10)
        
        # Configure tab order and focus
        username_entry.focus_set()
        self.root.bind('<Return>', lambda e: register_action())

    def build_dashboard(self):
        self.clear_screen()
        
        # Main container
        container = ttk.Frame(self.root, style='Card.TFrame', padding=20)
        container.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Header
        header_frame = ttk.Frame(container, style='Card.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(header_frame, text="🔐 Secure Vault Dashboard", style='Title.TLabel').pack(side='left')
        
        # User info and logout button
        user_frame = ttk.Frame(header_frame, style='Card.TFrame')
        user_frame.pack(side='right')
        
        ttk.Button(user_frame, 
                  text="🚪 Logout", 
                  command=self.logout,
                  style='Accent.TButton').pack(side='right', padx=5)
        
        # Main content
        content_frame = ttk.Frame(container, style='Card.TFrame')
        content_frame.pack(expand=True, fill='both')
        
        # Welcome message
        ttk.Label(content_frame, 
                 text="Welcome Back!", 
                 style='Subtitle.TLabel',
                 font=('Segoe UI', 16, 'bold')).pack(pady=(20, 30))
        
        # Buttons grid
        button_frame = ttk.Frame(content_frame, style='Card.TFrame')
        button_frame.pack(expand=True, fill='both', padx=40, pady=20)
        
        # Dashboard buttons
        buttons = [
            ("➕ Add Account", self.add_account_screen, "Add new account credentials"),
            ("🔍 Retrieve Account", self.retrieve_account_screen, "View or copy saved credentials"),
            ("🗑️ Delete Account", self.delete_account_screen, "Remove stored credentials"),
            ("⚙️ Settings", self.show_settings, "Application settings")
        ]
        
        for i, (text, command, desc) in enumerate(buttons):
            btn_frame = ttk.Frame(button_frame, style='Card.TFrame')
            btn_frame.grid(row=i//2, column=i%2, padx=15, pady=15, sticky='nsew')
            
            btn = ttk.Button(btn_frame, 
                           text=text, 
                           command=command,
                           style='Accent.TButton')
            btn.pack(fill='both', expand=True, ipady=15, ipadx=20)
            
            ttk.Label(btn_frame, 
                     text=desc, 
                     style='Subtitle.TLabel',
                     font=('Segoe UI', 9)).pack(pady=(8, 0))
            
            button_frame.columnconfigure(i%2, weight=1)
            button_frame.rowconfigure(i//2, weight=1)
        
        # Status bar
        status_frame = ttk.Frame(container, style='Card.TFrame')
        status_frame.pack(fill='x', pady=(20, 0))
        
        ttk.Label(status_frame, 
                 text="🔒 All data is encrypted and secure", 
                 style='Subtitle.TLabel',
                 font=('Segoe UI', 9)).pack(pady=10)
                 
    def show_settings(self):
        # Placeholder for settings dialog
        messagebox.showinfo("Settings", "Settings feature coming soon!")

    def add_account_screen(self):
        self.clear_screen()
        
        # Main container
        container = ttk.Frame(self.root, style='Card.TFrame', padding=25)
        container.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Header
        header_frame = ttk.Frame(container, style='Card.TFrame')
        header_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(header_frame, 
                 text="🔑 Add New Account", 
                 style='Title.TLabel').pack(side='left')
        
        # Back button
        ttk.Button(header_frame, 
                  text="← Back to Dashboard", 
                  command=self.build_dashboard,
                  style='Accent.TButton').pack(side='right')
        
        # Main content
        content_frame = ttk.Frame(container, style='Card.TFrame')
        content_frame.pack(expand=True, fill='both')
        
        # Form frame
        form_frame = ttk.Frame(content_frame, style='Card.TFrame')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Section header
        ttk.Label(form_frame, 
                 text="Account Information",
                 style='Subtitle.TLabel',
                 font=('Segoe UI', 14, 'bold')).grid(row=0, column=0, columnspan=4, pady=(0, 20), sticky='w')
        
        # Column headers
        headers = ["Platform", "Username", "Password"]
        for col, header in enumerate(headers):
            ttk.Label(form_frame, 
                     text=header,
                     style='Normal.TLabel',
                     font=('Segoe UI', 10, 'bold')).grid(row=1, column=col, padx=5, pady=5, sticky='w')
        
        # Rows container
        rows = []
        
        def add_row(row_num=None):
            if row_num is None:
                row_num = len(rows) + 2
                
            # Platform
            platform = ttk.Entry(form_frame, width=25, style='TEntry')
            platform.grid(row=row_num, column=0, padx=5, pady=8, sticky='ew')
            
            # Username
            username = ttk.Entry(form_frame, width=25, style='TEntry')
            username.grid(row=row_num, column=1, padx=5, pady=8, sticky='ew')
            
            # Password with show/hide toggle
            password_frame = ttk.Frame(form_frame, style='Card.TFrame')
            password_frame.grid(row=row_num, column=2, padx=5, pady=8, sticky='ew')
            
            password = ttk.Entry(password_frame, width=22, show='•', style='TEntry')
            password.pack(side='left', fill='x', expand=True)
            
            # Show/hide password button
            def toggle_password_visibility(entry, button):
                if entry['show'] == '•':
                    entry.config(show='')
                    button.config(text='👁️')
                else:
                    entry.config(show='•')
                    button.config(text='👁️‍🗨️')
            
            toggle_btn = ttk.Button(password_frame, 
                                 text='👁️‍🗨️',
                                 style='TButton',
                                 width=3,
                                 command=lambda e=password, b=None: toggle_password_visibility(e, b) if b else None)
            toggle_btn.pack(side='right')
            
            rows.append((platform, username, password))
            
            # Configure grid weights
            for i in range(3):
                form_frame.columnconfigure(i, weight=1)
            
            return row_num
        
        # Add first row
        add_row(2)
        
        # Add more rows button
        def add_more_rows():
            row_num = len(rows) + 2
            add_row(row_num)
            
            # Scroll to the new row if needed
            form_frame.update_idletasks()
            canvas = form_frame.master.master
            if hasattr(canvas, 'yview_moveto'):
                canvas.yview_moveto(1.0)
        
        add_row_btn = ttk.Button(form_frame,
                               text="+ Add Another Account",
                               command=add_more_rows,
                               style='Accent.TButton')
        add_row_btn.grid(row=100, column=0, columnspan=3, pady=20, sticky='ew')
        
        # Image selection
        image_frame = ttk.Frame(container, style='Card.TFrame', padding=15)
        image_frame.pack(fill='x', pady=(10, 0))
        
        ttk.Label(image_frame, 
                 text="🔒 Secure Storage Image",
                 style='Subtitle.TLabel',
                 font=('Segoe UI', 12, 'bold')).pack(anchor='w', pady=(0, 10))
        
        image_path_var = tk.StringVar()
        
        # Image selection controls
        image_control_frame = ttk.Frame(image_frame, style='Card.TFrame')
        image_control_frame.pack(fill='x', pady=5)
        
        image_entry = ttk.Entry(image_control_frame, 
                              textvariable=image_path_var, 
                              style='TEntry',
                              state='readonly')
        image_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))
        
        def browse_image():
            path = filedialog.askopenfilename(
                filetypes=[("Image files", "*.png;*.bmp")],
                title="Select an image to hide credentials in"
            )
            if path:
                image_path_var.set(path)
        
        browse_btn = ttk.Button(image_control_frame,
                              text="Browse...",
                              command=browse_image,
                              style='Accent.TButton')
        browse_btn.pack(side='left')
        
        # Help text
        ttk.Label(image_frame,
                 text="Select a PNG or BMP image to hide your credentials. The image will be modified to store your data securely.",
                 style='Subtitle.TLabel',
                 font=('Segoe UI', 9),
                 wraplength=700).pack(anchor='w', pady=(10, 0))
        
        # Action buttons
        button_frame = ttk.Frame(container, style='Card.TFrame')
        button_frame.pack(fill='x', pady=(20, 0))
        
        self.output_image_path = None
        
        def save_accounts():
            image_path = image_path_var.get()
            if not image_path:
                messagebox.showwarning("Error", "Please select an image file.")
                return

            # Show loading state
            save_btn.config(text="Saving...", state='disabled')
            self.root.update()

            existing_data = {}
            try:
                existing_data = decode_image(image_path)
            except Exception:
                existing_data = {}

            new_data_added = False
            for platform, username, password in rows:
                p = platform.get().strip()
                u = username.get().strip()
                pw = password.get().strip()
                if p and u and pw:
                    key = f"{p}|{u}"
                    new_data_added = True
                    existing_data[key] = pw

            if not new_data_added:
                save_btn.config(text="Save Accounts", state='normal')
                messagebox.showwarning("No Data", "Please enter at least one complete account.")
                return

            # Create output filename with timestamp
            import time
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            base_name = os.path.basename(image_path)
            name, ext = os.path.splitext(base_name)
            output_path = f"{name}_encrypted_{timestamp}{ext}"
            
            try:
                encode_image(image_path, existing_data, output_path)
                self.output_image_path = output_path  # save for download
                
                # Save to database
                for key in existing_data.keys():
                    p, u = key.split('|', 1)
                    add_account(self.current_user_id, p, u, output_path)
                
                save_btn.config(text="Save Accounts", state='normal')
                download_btn.state(['!disabled'])
                
                messagebox.showinfo(
                    "Success", 
                    f"✅ {len([k for k in existing_data.keys() if any(p.get().strip() == k.split('|')[0] and u.get().strip() == k.split('|')[1] for p, u, _ in rows)])} account(s) saved successfully!\n\n"
                    f"Encrypted image created:\n{os.path.abspath(output_path)}"
                )
            except Exception as e:
                save_btn.config(text="Save Accounts", state='normal')
                messagebox.showerror("Error", f"Failed to save accounts: {e}")

        def download_image():
            if not self.output_image_path:
                messagebox.showwarning("No Image", "Please save your credentials first.")
                return
                
            save_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG Image", "*.png")],
                title="Save Encrypted Image As",
                initialfile=os.path.basename(self.output_image_path)
            )
            
            if save_path:
                try:
                    import shutil
                    shutil.copyfile(self.output_image_path, save_path)
                    messagebox.showinfo(
                        "Success", 
                        f"✅ Encrypted image saved to:\n{save_path}"
                    )
                except Exception as err:
                    messagebox.showerror("Error", f"Failed to save image: {err}")

        # Save button
        save_btn = ttk.Button(button_frame,
                            text="💾 Save Accounts",
                            command=save_accounts,
                            style='Accent.TButton')
        save_btn.pack(pady=5, fill='x')
        
        # Download button
        download_btn = ttk.Button(button_frame,
                                 text="📥 Download Encrypted Image",
                                 command=download_image,
                                 style='Accent.TButton')
        download_btn.pack(pady=5, fill='x')
        download_btn.state(['disabled'])  # Disabled until accounts are saved

        
    def retrieve_account_screen(self):
        self.clear_screen()
        frame = ttk.Frame(self.root, padding=25, style='TFrame')
        frame.pack()

        ttk.Label(frame, text="Retrieve Account", font=('Arial', 16, 'bold')).pack(pady=10)

        def upload_and_decode():
            path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.bmp")])
            if not path:
                return
            accounts = decode_image(path)
            if not accounts:
                messagebox.showinfo("No Data", "No account details found in this image.")
                return
            display = ""
            for k, v in accounts.items():
                plat, user = k.split('|')
                display += f"Platform: {plat}\nUsername: {user}\nPassword: {v}\n\n"
            messagebox.showinfo("Account Found", display)

        ttk.Button(frame, text="Upload Image", command=upload_and_decode).pack(pady=16)
        ttk.Button(frame, text="Back to Dashboard", command=self.build_dashboard).pack(pady=8)

    def delete_account_screen(self):
        self.clear_screen()
        frame = ttk.Frame(self.root, padding=25, style='TFrame')
        frame.pack()

        ttk.Label(frame, text="Delete Account", font=('Arial', 16, 'bold')).pack(pady=10)

        accounts = get_accounts(self.current_user_id)
        listbox = tk.Listbox(frame, width=60, height=8)
        acc_map = {}

        for idx, (acc_id, platform, username, image_path) in enumerate(accounts):
            entry = f"{acc_id}: {platform} | {username} [{image_path}]"
            listbox.insert(tk.END, entry)
            acc_map[idx] = acc_id
        listbox.pack(pady=8)

        def delete_selected():
            sel = listbox.curselection()
            if not sel:
                messagebox.showwarning("Error", "Select account to delete.")
                return
            idx = sel[0]
            acc_id = acc_map[idx]
            confirm = messagebox.askyesno("Confirm", "Are you sure to delete?")
            if confirm:
                delete_account(acc_id)
                messagebox.showinfo("Deleted", "Account deleted.")
                self.delete_account_screen()

        ttk.Button(frame, text="Delete Selected", command=delete_selected).pack(pady=10)
        ttk.Button(frame, text="Back", command=self.build_dashboard).pack(pady=8)

    def logout(self):
        self.current_user_id = None
        self.build_login_screen()


def main():
    root = tk.Tk()
    root.geometry("680x500")
    PasswordManagerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
