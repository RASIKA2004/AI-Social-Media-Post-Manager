"""from flask import Flask, render_template

# Create the Flask application
app = Flask(__name__) #main application handle all requests and responses

# Home Route
@app.route("/") #when someone visits url , run the function home
def home():
      return render_template("index.html") #return this message when someone visits the home page
# Run the application
if __name__ == "__main__":
    app.run(debug=True) 
    #Automatically reload when you save changes.
    #Show detailed error messages if something goes wrong."""

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)