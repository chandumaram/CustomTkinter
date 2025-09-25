import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Progress Bar")

def click_my_button():
    my_progressbar.step()
    my_label.configure(text=int(my_progressbar.get()*100))

def click_start_button():
    my_progressbar.start()

def click_stop_button():
    my_progressbar.stop()

my_progressbar = ctk.CTkProgressBar(root, 
                                    orientation="horizontal", # vertical 
                                    mode="determinate", 
                                    determinate_speed=.5, 
                                    indeterminate_speed=0.5, 
                                    width=300, 
                                    height=30, 
                                    corner_radius=20, 
                                    border_width=2, 
                                    border_color="red", 
                                    fg_color="green", 
                                    progress_color="pink"
                                    )
my_progressbar.pack(pady=40)
# Set the default progress starting point
my_progressbar.set(0)

my_button = ctk.CTkButton(root, text="Click Me", command=click_my_button)
my_button.pack(pady=40)

start_button = ctk.CTkButton(root, text="Start", command=click_start_button)
start_button.pack(pady=10)

stop_button = ctk.CTkButton(root, text="Stop", command=click_stop_button)
stop_button.pack(pady=10)

my_label = ctk.CTkLabel(root, text="", font=("Helvetica", 18))
my_label.pack(pady=20)


root.mainloop()