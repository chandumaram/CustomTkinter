import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Segmented Buttons")


# create our function
def click_seg(value):
    my_label.configure(text=f"Hello {value}") 

# Our button values
my_values = ["chandu", "ammu", "kalyan"]
# create the button
my_seg_button = ctk.CTkSegmentedButton(root, 
                                       values=my_values, 
                                       width=300, 
                                       height=100,
                                       font=("Helvetica", 18), 
                                       corner_radius=3, 
                                       border_width=5, 
                                       fg_color="red", 
                                       selected_color="green", 
                                       selected_hover_color="purple", 
                                       unselected_color="pink", 
                                       unselected_hover_color="orange", 
                                       text_color="yellow", 
                                       state="normal", 
                                       text_color_disabled="blue",
                                       dynamic_resizing=True,
                                       command=click_seg)
my_seg_button.pack(pady=40)

# set default selection
my_seg_button.set("chandu")

my_label = ctk.CTkLabel(root, text="", font=("Helvetica", 18))
my_label.pack(pady=20)

root.mainloop()