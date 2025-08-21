import tkinter as tk
import random

from ctypes import windll
windll.shcore.SetProcessDpiAwareness(1)

# Trig table values
trig_values = {
    ("sin", "0°"): "0",
    ("sin", "30°"): "1/2",
    ("sin", "45°"): "√2/2",
    ("sin", "60°"): "√3/2",
    ("sin", "90°"): "1",
    
    ("cos", "0°"): "1",
    ("cos", "30°"): "√3/2",
    ("cos", "45°"): "√2/2",
    ("cos", "60°"): "1/2",
    ("cos", "90°"): "0",
    
    ("tan", "0°"): "0",
    ("tan", "30°"): "1/√3",
    ("tan", "45°"): "1",
    ("tan", "60°"): "√3",
    ("tan", "90°"): "undef"
}


class FlashCardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Trig Flash Cards")
        self.root.geometry("400x400")
        
        self.question_label = tk.Label(root, text="", font=("Arial", 20))
        self.question_label.pack(pady=20)
        
        # Frame for multiple-choice buttons
        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=10)
        
        self.choice_buttons = []
        for i in range(4):
            btn = tk.Button(self.button_frame, text="", font=("Arial", 14), width=10, command=lambda i=i: self.check_answer(i))
            btn.grid(row=i//2, column=i%2, padx=10, pady=10)
            self.choice_buttons.append(btn)
        
        self.feedback_label = tk.Label(root, text="", font=("Arial", 16))
        self.feedback_label.pack(pady=10)
        
        self.next_button = tk.Button(root, text="Next Question", font=("Arial", 14), command=self.next_question)
        self.next_button.pack(pady=10)
        self.next_button.config(state="disabled")
        
        self.next_question()
    
    def next_question(self):
        self.feedback_label.config(text="")
        self.next_button.config(state="disabled")
        
        # reset button colors
        for btn in self.choice_buttons:
            btn.config(bg="SystemButtonFace", state="normal")
        
        self.current_question = random.choice(list(trig_values.keys()))
        func, angle = self.current_question
        self.correct_answer = trig_values[self.current_question]
        self.question_label.config(text=f"{func} {angle}")
        
        # generate answer choices
        all_answers = list(set(trig_values.values()))
        wrong_answers = [ans for ans in all_answers if ans != self.correct_answer]
        choices = random.sample(wrong_answers, 3)  # pick 3 wrong answers
        choices.append(self.correct_answer)        # add the correct one
        random.shuffle(choices)
        
        self.choices = choices
        for i, btn in enumerate(self.choice_buttons):
            btn.config(text=choices[i])
    
    def check_answer(self, idx):
        chosen = self.choices[idx]
        if chosen == self.correct_answer:
            self.feedback_label.config(text="✅ Correct!", fg="green")
            self.choice_buttons[idx].config(bg="lightgreen")
        else:
            self.feedback_label.config(text=f"❌ Wrong! Correct: {self.correct_answer}", fg="red")
            self.choice_buttons[idx].config(bg="red")
            # highlight correct one
            for btn in self.choice_buttons:
                if btn.cget("text") == self.correct_answer:
                    btn.config(bg="lightgreen")
        
        # disable all buttons
        for btn in self.choice_buttons:
            btn.config(state="disabled")
        
        self.next_button.config(state="normal")


# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = FlashCardApp(root)
    root.mainloop()
