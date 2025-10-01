from flask import Flask, render_template, request, redirect, url_for

# Initialize the Flask application
app = Flask(__name__)

@app.route('/')
def home():
    """
    Renders the main portfolio page (index.html).
    """
    return render_template('index.html')

@app.route('/submit_form', methods=['POST'])
def submit_form():
    """
    Handles the contact form submission.
    This function is triggered when a POST request is sent to the /submit_form URL.
    """
    if request.method == 'POST':
        try:
            # Get the data from the form fields
            name = request.form['name']
            email = request.form['email']
            message = request.form['message']
            
            # --- IMPORTANT ---
            # In a real-world application, you would do something more robust here, such as:
            # 1. Save the message to a database (e.g., SQLite, PostgreSQL).
            # 2. Send an email notification to yourself.
            # 3. Integrate with a service like Formspree or Netlify Forms.
            #
            # For this example, we will just print the data to the server console.
            print("--- NEW CONTACT FORM SUBMISSION ---")
            print(f"Name: {name}")
            print(f"Email: {email}")
            print(f"Message: {message}")
            print("------------------------------------")
            
            # Redirect back to the home page's contact section with a success flag
            return redirect(url_for('home', _anchor='contact', success='true'))
        
        except Exception as e:
            # Log the error and return an error message if something goes wrong
            print(f"An error occurred while processing the form: {e}")
            return "Sorry, there was an error submitting your form. Please try again."
            
    # If someone tries to access this URL via GET, just redirect them home.
    return redirect(url_for('home'))

if __name__ == '__main__':
    # The app.run() call starts the Flask development server.
    # debug=True enables auto-reloading when you save changes and provides detailed error pages.
    # IMPORTANT: Never run with debug=True in a production environment!
    app.run(debug=True)
