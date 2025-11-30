import tkinter as tk
from tkinter import messagebox, Toplevel, Canvas, Frame, Scrollbar
import pandas as pd
from tkinter import ttk

def generate_risk_templates():
    """Generate risk templates based on 'No' responses."""
    return {
        "Do you use strong, unique passwords for all accounts?": {
            "Identifiable Risk": "Password reuse or weak passwords.",
            "Potential Cost": "Unauthorized access to accounts, data breaches, financial loss.",
            "Mitigation Strategy": "Implement a password manager to ensure unique and strong passwords.",
            "Implementation Guidelines": "Train employees on password hygiene, enforce password complexity rules, and set up reminders for periodic changes."
        },
        "Do you enforce multi-factor authentication (MFA) for sensitive systems?": {
            "Identifiable Risk": "Single-factor authentication vulnerability.",
            "Potential Cost": "Compromised accounts due to stolen or guessed passwords.",
            "Mitigation Strategy": "Enable MFA for all critical systems and accounts.",
            "Implementation Guidelines": "Use tools like Google Authenticator or hardware tokens, and require MFA during logins for all employees."
        },
        "Do you conduct regular cybersecurity training for employees?": {
            "Identifiable Risk": "Employee unawareness of threats like phishing or social engineering.",
            "Potential Cost": "Data breaches, financial loss, and operational downtime.",
            "Mitigation Strategy": "Schedule periodic training sessions for all employees.",
            "Implementation Guidelines": "Use interactive sessions, online modules, and simulated phishing exercises to reinforce learning."
        },
    }

# def show_detailed_template(question):
#     """Display a detailed template for a specific question."""
#     template = risk_templates.get(question)
#     if not template:
#         return
    
#     # Create a new window for the template
#     template_window = Toplevel(root)
#     template_window.title("Risk Mitigation Template")
#     template_window.configure(bg="#1e1e1e")
    
#     row = 0
#     for header, content in template.items():
#         tk.Label(template_window, text=f"{header}:", font=("Arial", 10, "bold"), fg="white", bg="#1e1e1e", anchor="w").grid(row=row, column=0, sticky="w", padx=10, pady=5)
#         tk.Label(template_window, text=content, font=("Arial", 9), fg="#bdbdbd", bg="#1e1e1e", wraplength=400, justify="left").grid(row=row+1, column=0, sticky="w", padx=20)
#         row += 2

def extract_questions_and_risk_templates(excel_file):
    # Load the Excel file
    df = pd.read_excel(excel_file)
    
    # Initialize dictionaries
    questions = {}
    risk_templates = {}
    
    # Iterate through each row in the dataframe to populate the dictionaries
    for index, row in df.iterrows():
        question = row['Question to Ask']
        # score = row['Score']
        identifiable_risk = row['Identifiable Risks']
        risk_cost = row['Risk Cost']
        mitigation_strategy = row['Mitigation Strategy']
        implementation_guidelines = row['Implementation Guideline']
        
        # Add the question and score to the questions dictionary
        questions[question] = 10
        
        # Add the question and associated risk template to the risk_templates dictionary
        risk_templates[question] = {
            "Identifiable Risk": identifiable_risk,
            "Risk Cost": risk_cost,
            "Mitigation Strategy": mitigation_strategy,
            "Implementation Guidelines": implementation_guidelines
        }
    
    return questions, risk_templates

def calculate_score():
    """Calculate the cybersecurity score and display results."""
    total_score = 0
    max_score = sum(questions.values())
    no_responses = []  # To track "No" responses
    
    for question, weight in questions.items():
        response = responses[question].get()
        if response == "yes":
            total_score += weight
        elif response == "not sure":
            total_score += weight // 2
        elif response == "no":
            no_responses.append(question)
    
    security_percentage = (total_score / max_score) * 100
    level = ("Your cybersecurity is strong. Keep up the good work!" if security_percentage >= 80 else
             "Your cybersecurity is moderate. There's room for improvement." if security_percentage >= 50 else
             "Your cybersecurity is weak. Immediate action is needed to protect your business!")
    
    security_percentage = (total_score / max_score) * 100
    level = ("Your cybersecurity is strong. Keep up the good work!" if security_percentage >= 80 else
             "Your cybersecurity is moderate. There's room for improvement." if security_percentage >= 50 else
             "Your cybersecurity is weak. Immediate action is needed to protect your business!")

    # Custom green-themed result window (replacing messagebox)
    result_window = Toplevel(root)
    result_window.title("Assessment Results")
    result_window.configure(bg="#dce4e1")  # Set background to light green
    
    # Window size and position (optional)
    result_window.geometry("400x300")
    
    # Title label
    title_label = tk.Label(result_window, text="Assessment Complete!", font=("Arial", 14, "bold"), fg="#344e41", bg="#dce4e1")
    title_label.pack(pady=10)
    
    # Total score and security percentage
    score_label = tk.Label(result_window, text=f"Your total security score: {total_score}/{max_score}", font=("Arial", 12), fg="#344e41", bg="#dce4e1")
    score_label.pack(pady=5)
    
    percentage_label = tk.Label(result_window, text=f"Security Percentage: {security_percentage:.2f}%", font=("Arial", 12), fg="#344e41", bg="#dce4e1")
    percentage_label.pack(pady=5)
    
    # Cybersecurity level message
    level_label = tk.Label(result_window, text=level, font=("Arial", 12, "italic"), fg="#344e41", bg="#dce4e1")
    level_label.pack(pady=15)
    
    # Close button
    close_button = tk.Button(result_window, text="Close", font=("Arial", 12), fg="white", bg="#344e41", 
                         command=lambda: [result_window.destroy(), mitigation_module(no_responses)])
    close_button.pack(pady=10)

def mitigation_module(no_responses):
    if no_responses:
        # Create a new window to show detailed risk templates for unanswered questions
        no_template_window = Toplevel(root)
        no_template_window.title("Detailed Risk Templates")
        no_template_window.configure(bg="#dce4e1")  # Set background to light green

        canvas = Canvas(no_template_window, bg="#dce4e1")
        scrollbar = Scrollbar(no_template_window, orient="vertical", command=canvas.yview, bg="#dce4e1")
        scrollable_frame = Frame(canvas, bg="#dce4e1")
        scrollable_frame.pack(pady=10)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Title label for the window
        tk.Label(scrollable_frame, text="How to improve your Cyber Security vulnerabilities", font=("Arial", 14, "bold"), fg="#344e41", bg="#dce4e1").pack(pady=10)
        
        # Iterate over all the unanswered questions and show their templates in separate boxes
        for question in no_responses:
            # Create a box (frame) for each question
            question_box = Frame(scrollable_frame, bg="#dce4e1", bd=2, relief="groove", padx=10, pady=10)
            question_box.pack(pady=10, padx=20, fill="x", anchor="n")  # Make the box fill horizontally and align it to the top
            
            # Add question label inside the box
            tk.Label(question_box, text=f"Question: {question}", font=("Arial", 12, "bold"), fg="#344e41", bg="#dce4e1", wraplength=350).pack(anchor="n", pady=5)
            
            # Get the template for the question and add its content in the box
            template = risk_templates.get(question, {})
            for header, content in template.items():
                # Add each section (header and content) as a label inside the box
                tk.Label(question_box, text=f"{header}:", font=("Arial", 10, "bold"), fg="#344e41", bg="#dce4e1").pack(anchor="w", padx=10)
                tk.Label(question_box, text=content, wraplength=350, fg="#344e41", bg="#dce4e1", justify="left").pack(anchor="w", padx=20, pady=5)
        
        # Pack the canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")



questions = {
    "Do you use strong, unique passwords for all accounts?": 10,
    "Do you enforce multi-factor authentication (MFA) for sensitive systems?": 15,
    "Do you conduct regular cybersecurity training for employees?": 10,
}

risk_templates = generate_risk_templates()

# questions, risk_templates = extract_questions_and_risk_templates('cybersecurity_template.xlsx')

# Create main window
root = tk.Tk()
root.title("Cyber Hub - Cybersecurity Calculator")
root.geometry("600x400")
root.configure(bg="#dce4e1")

# Header
header = tk.Label(root, text="Welcome to your Cyber Hub - let's fortify your business in just 5 minutes!", 
                  font=("Arial", 14, "bold"), bg="#dce4e1", fg="#344e41", wraplength=550, justify="center")
header.pack(pady=20)

# # Create a frame for the scrollable area
# canvas = tk.Canvas(root, bg="#dce4e1", highlightthickness=0)
# canvas.pack(side="left", fill="both", expand=True)

# # Add a scrollbar to the canvas
# scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
# scrollbar.pack(side="right", fill="y")

# # Configure the canvas to use the scrollbar
# canvas.configure(yscrollcommand=scrollbar.set)

# # Create a frame inside the canvas to hold the questions
# questions_frame = tk.Frame(canvas, bg="#dce4e1")

# # Add the questions_frame to the canvas
# canvas.create_window((0, 0), window=questions_frame, anchor="nw")

# # Populate questions_frame with questions
# responses = {}
# for idx, (question, weight) in enumerate(questions.items()):
#     question_label = tk.Label(questions_frame, text=f"{idx+1}. {question}", font=("Arial", 12), bg="#dce4e1", fg="#344e41", wraplength=550)
#     question_label.pack(anchor="w", pady=5)
    
#     response_var = tk.StringVar(value="no")
#     responses[question] = response_var
    
#     tk.Radiobutton(questions_frame, text="Yes", variable=response_var, value="yes", font=("Arial", 10), bg="#dce4e1", fg="#344e41", highlightthickness=0).pack(anchor="w", padx=20)
#     tk.Radiobutton(questions_frame, text="No", variable=response_var, value="no", font=("Arial", 10), bg="#dce4e1", fg="#344e41", highlightthickness=0).pack(anchor="w", padx=20)
#     tk.Radiobutton(questions_frame, text="Not Sure", variable=response_var, value="not sure", font=("Arial", 10), bg="#dce4e1", fg="#344e41", highlightthickness=0).pack(anchor="w", padx=20)

# # Adjust canvas scroll region whenever questions_frame is resized
# def update_scroll_region(event):
#     canvas.configure(scrollregion=canvas.bbox("all"))

# questions_frame.bind("<Configure>", update_scroll_region)

# # Enable mousewheel scrolling
# def on_mousewheel(event):
#     canvas.yview_scroll(-1 * int(event.delta / 120), "units")

# canvas.bind_all("<MouseWheel>", on_mousewheel)  # Windows and MacOS

# Questions Section
questions_frame = tk.Frame(root, bg="#dce4e1")
questions_frame.pack(pady=10)

responses = {}
for idx, (question, weight) in enumerate(questions.items()):
    # Update label text and background colors to reflect the green theme
    question_label = tk.Label(questions_frame, text=f"{idx+1}. {question}", font=("Arial", 12), bg="#dce4e1", fg="#344e41", anchor="w", wraplength=550)
    question_label.pack(anchor="w", pady=5)  # Add pack() to display the label
    
    response_var = tk.StringVar(value="no")
    responses[question] = response_var
    
    # Green-themed radiobuttons
    tk.Radiobutton(questions_frame, text="Yes", variable=response_var, value="yes", font=("Arial", 10), bg="#dce4e1", fg="#344e41", anchor="w", highlightthickness=0).pack(anchor="w", padx=20)
    tk.Radiobutton(questions_frame, text="No", variable=response_var, value="no", font=("Arial", 10), bg="#dce4e1", fg="#344e41", anchor="w", highlightthickness=0).pack(anchor="w", padx=20)
    tk.Radiobutton(questions_frame, text="Not Sure", variable=response_var, value="not sure", font=("Arial", 10), bg="#dce4e1", fg="#344e41", anchor="w", highlightthickness=0).pack(anchor="w", padx=20)

tk.Button(root, text="Calculate Score", command=calculate_score, bg="#007acc", fg="white", font=("Arial", 10), padx=10, pady=5).pack(pady=20)

root.mainloop()