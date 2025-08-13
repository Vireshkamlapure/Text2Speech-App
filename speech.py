import tkinter as tk
import pyttsx3
import platform

class specch():
    def __init__(self , root):
        self.root = root
        self.root.title("Text to Specch")
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
    
        heading_label = tk.Label(self.root , text="Text To Speech" , bg="blue" , fg="white" , bd=5, relief="groove" , font=("Arial" , 40 , "bold"))
        heading_label.pack(side="top" , fill="x")
        
        
        mainFrame = tk.Frame(self.root , bg="skyblue" , bd=5 , relief="ridge")
        frame_width = 450
        frame_height = 550
        x = (root.winfo_screenwidth() // 2) - (frame_width // 2)
        y = (root.winfo_screenheight() // 2) - (frame_height // 2)
        mainFrame.place(x=x , y=y , width=frame_width , height=frame_height)
        
        textLabel = tk.Label(mainFrame , text="Enter Your Text " , bg="skyblue" , font=("Arial" , 20 , "bold"))
        textLabel.grid(row=0,column=0, padx=110 , pady=30)
        
        self.text = tk.Text(mainFrame , bd=3 ,width=35 ,height=5 , relief="sunken", font=("Arial" , 14) , cursor="xterm")
        self.text.grid(row=1,column=0,padx=20,pady=20)
        
        btn = tk.Button(mainFrame, bg="light gray" , command=self.speak ,width=20 , text="Speech" ,  font=("Arial" , 20 , "bold") , cursor="hand2" )
        btn.grid(row=2,column=0, padx=20 , pady=22)
        
        #setting up the voice for different os
        self.engine = pyttsx3.init()
        self.set_default_voice()
        
    def set_default_voice(self):
        voices = self.engine.getProperty("voices")
        system = platform.system()
        
        if system == "Windows":
            self.engine.setProperty("voices",voices[0].id)
        elif system == "Darwin":  # macOS
            self.engine.setProperty('voice', 'com.apple.speech.synthesis.voice.alex')
        elif system == "Linux":
            self.engine.setProperty('voice', voices[0].id)
        
        
        
    def speak(self):
        textstring = self.text.get('1.0',tk.END.strip())
        if textstring:
            self.engine.say(textstring)
            self.engine.runAndWait()
        

root = tk.Tk()
obj = specch(root)
root.mainloop()