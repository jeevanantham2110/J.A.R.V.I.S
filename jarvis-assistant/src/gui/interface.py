class JarvisGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("JARVIS Assistant")
        self.master.geometry("400x600")
        
        self.display = Text(master, wrap='word')
        self.display.pack(expand=True, fill='both')
        
        self.input_frame = Frame(master)
        self.input_frame.pack(fill='x')
        
        self.user_input = Entry(self.input_frame)
        self.user_input.pack(side='left', expand=True, fill='x')
        
        self.submit_button = Button(self.input_frame, text="Submit", command=self.get_user_input)
        self.submit_button.pack(side='right')
        
    def update_display(self, message):
        self.display.insert(END, message + "\n")
        self.display.see(END)
        
    def get_user_input(self):
        user_text = self.user_input.get()
        self.user_input.delete(0, END)
        self.update_display("You: " + user_text)
        return user_text