import qrcode
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
from pyzbar.pyzbar import decode

# ---------------- QR GENERATOR ----------------
def generate_qr():
    data = entry.get()
    if data == "":
        messagebox.showerror("Error", "Enter some text")
        return

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=5
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="blue", back_color="white")
    img.save("qr_code.png")

    messagebox.showinfo("Success", "QR Code Generated!")
    show_qr("qr_code.png")

def show_qr(path):
    img = Image.open(path)
    img = img.resize((200, 200))
    img = ImageTk.PhotoImage(img)

    qr_label.config(image=img)
    qr_label.image = img

# ---------------- QR SCANNER ----------------
def scan_qr():
    cap = cv2.VideoCapture(0)

    while True:
        _, frame = cap.read()
        for barcode in decode(frame):
            data = barcode.data.decode("utf-8")
            messagebox.showinfo("Scanned QR", data)
            cap.release()
            cv2.destroyAllWindows()
            return

        cv2.imshow("QR Scanner", frame)

        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# ---------------- SAVE FILE ----------------
def save_qr():
    file = filedialog.asksaveasfilename(defaultextension=".png")
    if file:
        img = Image.open("qr_code.png")
        img.save(file)
        messagebox.showinfo("Saved", "QR saved successfully!")

# ---------------- UI ----------------
root = Tk()
root.title("Smart QR System")
root.geometry("500x600")
root.config(bg="#0f172a")

title = Label(root, text="QR Code Generator & Scanner",
              font=("Arial", 16, "bold"), fg="white", bg="#0f172a")
title.pack(pady=20)

entry = Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=10)

Button(root, text="Generate QR", command=generate_qr,
       bg="#22c55e", fg="white", width=20).pack(pady=10)

Button(root, text="Scan QR", command=scan_qr,
       bg="#3b82f6", fg="white", width=20).pack(pady=10)

Button(root, text="Save QR", command=save_qr,
       bg="#f59e0b", fg="white", width=20).pack(pady=10)

qr_label = Label(root, bg="#0f172a")
qr_label.pack(pady=20)

root.mainloop()