import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Tabview")


def click_tab():
    my_button.configure(text="You Clicked The Tab Button")

# create Tabview
my_tab = ctk.CTkTabview(root,
                        width=600, 
                        height=250, 
                        corner_radius=10, 
                        fg_color="silver", 
                        segmented_button_fg_color="red", 
                        segmented_button_selected_color="green", 
                        segmented_button_selected_hover_color="pink", 
                        segmented_button_unselected_hover_color="purple", 
                        segmented_button_unselected_color="yellow", 
                        text_color="red", 
                        state="normal", # disabled
                        command=click_tab
                        )
my_tab.pack(pady=10)

# creates Tabs
tab_1 = my_tab.add("Tab 1")
tab_2 = my_tab.add("Tab 2")

# put stuff in Tabs 
my_button = ctk.CTkButton(tab_1, text="Click Me!")
my_button.pack(pady=40)


root.mainloop()