import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Scrollable Frame")

# Create a Scrollable Frame
my_frame = ctk.CTkScrollableFrame(root,
                                  orientation="vertical", # vertical, horizontal, 
                                  width=300, 
                                  height=200, 
                                  label_text="Hello World!", 
                                  label_fg_color="lightblue", 
                                  label_text_color="blue", 
                                  label_font=("Helvetica", 18), 
                                  label_anchor="center", # n, ne, e, se, s, sw, w, nw, center 
                                  border_width=3, 
                                  border_color="green", 
                                  fg_color="red", 
                                  scrollbar_fg_color="yellow",
                                  scrollbar_button_color="orange",
                                  scrollbar_button_hover_color="blue", 
                                  corner_radius=10
                                  )
my_frame.pack(pady=30)

# for loop for buttons
for x in range(20):
    ctk.CTkButton(my_frame, text="This is a Button!").pack(pady=10)

root.mainloop()