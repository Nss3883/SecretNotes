from tkinter import *
from tkinter import messagebox
import base64

def encode(key, clear):
    enc = []
    for i in range len(clear):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc.encode()).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_and_encrypt():
    title = title_entry.get()
    master = master_secret_entry.get()
    message = input_text.get("1.0",END)

    if len(title) == 0 or len(master) == 0 or len(message) == 0:
        messagebox.showinfo(title="Error!", message="Please enter all info!")
    else:
        #encryption
        message_encrypted = encode(master, message)
        try:
            with open("mysecret.txt", "a") as data_file:
                data_file.write(f"{title}\n{message_encrypted}")
        except:
            with open("mysecret.txt", "w") as data_file:
                data_file.write(f"{title}\n{message_encrypted}")
        finally:
            title_entry.delete(0, END)
            master_secret_entry.delete(0, END)
            input_text.delete("1.0", END)

def decrypt():
    message_encrypted = input_text.get("1.0",END)
    master = master_secret_entry.get()

    if len(master) == 0 or len(message_encrypted) == 0:
        messagebox.showinfo(title="Error!", message="Please enter all info!")
    else:
        try:
            message_decrypted = decode(master, message_encrypted)
            input_text.delete("1.0", END)
            input_text.insert("1.0", message_decrypted)
        except:
            messagebox.showinfo(title="Error!", message="Please enter encrypted text!")

#UI

window = Tk()
window.title("Secret Notes")
window.config(padx=30, pady=30)

photo = PhotoImage(file="12366723.png")
photo_label = Label(image=photo)
photo_label.pack()


title_info_label = Label(text="Enter Your Title",font=("Verdana", 15, "normal"))
title_info_label.pack()

title_entry = Entry(width=30)
title_entry.pack()

input_label = Label(text="Enter Your Secret",font=("Verdana", 15, "normal"))
input_label.pack()

input_text = Text(width=50, height=25)
input_text.pack()

master_secret_label = Label(text="Enter Your Master Key",font=("Verdana", 15, "normal"))
master_secret_label.pack()

master_secret_entry = Entry(width=30)
master_secret_entry.pack()

save_button = Button(text="Save & Encrypt", command=save_and_encrypt)
save_button.pack()

decrypt_button = Button(text="Decrypt", command=decrypt)
decrypt_button.pack()

window.mainloop()