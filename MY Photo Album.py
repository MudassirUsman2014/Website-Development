from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk, ImageDraw


def load_album_image(filename="photo.jpg", size=(300, 200)):
    try:
        img = Image.open(filename)
    except FileNotFoundError:
        # Fallback placeholder image if photo.jpg isn't in the folder yet
        img = Image.new("RGB", size, color=(210, 195, 240))
        draw = ImageDraw.Draw(img)
        draw.text((65, 90), "photo.jpg not found", fill=(60, 20, 100))

    img = img.resize(size, Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(img)


def show_reaction():
    messagebox.showinfo("Photo Reaction", "This is a beautiful memory!")


def open_photo_details():
    details_window = Toplevel(window)
    details_window.title("Photo Details")
    details_window.geometry("360x240")
    details_window.config(bg="lightyellow")
    details_window.transient(window)

    heading = Label(
        details_window,
        text="Photo Details",
        font=("Arial", 16, "bold"),
        bg="lightyellow",
        fg="purple",
    )
    heading.pack(pady=(16, 8))

    info_text = (
        "Photo Name: My Favourite Memory\n"
        "Category: Personal Album\n"
        "File: photo.jpg\n"
        "Description: A special moment saved in my album."
    )
    details_label = Label(
        details_window,
        text=info_text,
        font=("Arial", 11),
        bg="lightyellow",
        fg="#222222",
        justify="left",
    )
    details_label.pack(pady=10, padx=20)

    close_button = Button(
        details_window,
        text="Close",
        font=("Arial", 11, "bold"),
        bg="purple",
        fg="white",
        padx=14,
        pady=4,
        command=details_window.destroy,
    )
    close_button.pack(pady=12)


# Main Window
window = Tk()
window.title("My Photo Album")
window.geometry("450x500")
window.config(bg="lavender")

# Title Label
title_label = Label(
    window,
    text="My Photo Album",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="purple",
    width=24,
    pady=8,
)
title_label.pack(pady=16)

# Image Display (keep a reference to photo so Tkinter doesn't garbage-collect it)
photo = load_album_image("photo.jpg", size=(300, 200))
image_label = Label(window, image=photo, bg="lavender", bd=2, relief="groove")
image_label.pack(pady=10)

# Action Buttons
reaction_button = Button(
    window,
    text="React to Photo",
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    width=18,
    pady=6,
    command=show_reaction,
)
reaction_button.pack(pady=(18, 8))

details_button = Button(
    window,
    text="View Photo Details",
    font=("Arial", 12, "bold"),
    bg="#16a34a",
    fg="white",
    width=18,
    pady=6,
    command=open_photo_details,
)
details_button.pack(pady=8)

window.mainloop()