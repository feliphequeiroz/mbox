
from flask import Flask, render_template, request
from parser import MboxParser

app = Flask(__name__)

print("Building index for mbox file... This may take a moment.")
mbox_file = "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"
parser = MboxParser(mbox_file)
print(f"Index built. Found {len(parser.index)} messages.")

@app.route("/")
def index():
    """
    Renders the main page with a list of emails.
    """
    query = request.args.get("query")
    
    if query:
        messages = list(parser.search_messages(query))
    else:
        messages = parser.get_messages(limit=50)
        
    return render_template("index.html", messages=messages, query=query)

@app.route("/email/<int:email_id>")
def email(email_id):
    """
    Renders a single email.
    """
    full_message = parser.get_full_message(email_id)
    if full_message:
        email_data = {
            "from": full_message["from"],
            "to": full_message["to"],
            "subject": full_message["subject"],
            "date": full_message["date"],
            "body": parser.get_email_body(full_message)
        }
        return render_template("email.html", email=email_data)
    return "Email not found", 404

if __name__ == "__main__":
    app.run(debug=True)
