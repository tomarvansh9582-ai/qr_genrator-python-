import tkinter as tk
from tkinter import messagebox
import qrcode as qr
import PIL
def gen_QR():
    data=entry.get()
    if data=="":
        messagebox.showerror("Error","Enter some text or image ")
        return
    r=qr.make()
    r=qr.QRCode(version=1,box_size=10,border=5)
    r.add_data(data)
    r.make(fit=True)
    img=r.make_image(fill_colour="black",back_color="yellow")
    messagebox.showinfo("info","image have been saved in hiii3.png")
    img.save("hii3.png")
#UI
root=tk.Tk()
root.title("CUSTOM QR GENERATOR")
root.geometry("300x300")
tk.Label(root,text="ENTER TEXT/URL").pack(pady=12)
entry=tk.Entry(root,width=40)
entry.pack(pady=6)
tk.Button(root,text="GENRATE QR CODE",fg="red",bg="white",command=gen_QR).pack(pady=20)
qr_Label=tk.Label(root).pack(pady=25)
root.mainloop() 
