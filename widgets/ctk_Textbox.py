import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Textbox")


thing = ''

# functions
def delete():
    my_text.delete(0.0, 'end')

def copy():
    global thing
    thing = my_text.get(0.0, 'end')

def paste():
    if thing:
        my_text.insert('end', thing)
    else:
        my_text.insert('end', "There is nothing to paste!!")


my_text = ctk.CTkTextbox(root,
                        width=600, 
                        height=200, 
                        corner_radius=1, 
                        border_width=10, 
                        border_color="#003660",
                        border_spacing=10, 
                        fg_color="silver", 
                        text_color="black", 
                        font=("Helvetica", 18), 
                        wrap="char", # (Default) char, word, none 
                        activate_scrollbars=True, 
                        scrollbar_button_color="#003660", 
                        scrollbar_button_hover_color="red"                       
                        )
my_text.pack(pady=20)

my_frame = ctk.CTkFrame(root)
my_frame.pack(pady=10)

delete_button = ctk.CTkButton(my_frame, text="Delete", command=delete)
copy_button = ctk.CTkButton(my_frame, text="Copy", command=copy)
paste_button = ctk.CTkButton(my_frame, text="Paste", command=paste)

delete_button.grid(row=0, column=0)
copy_button.grid(row=0, column=1, padx=10)
paste_button.grid(row=0, column=2)



root.mainloop()