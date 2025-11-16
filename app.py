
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
    message_info = parser.get_message_info(email_id)
    if not message_info:
        return "Email not found", 404

    message_bytes = parser.get_full_message_bytes(email_id)
    if not message_bytes:
        return "Could not read email content", 404
        
    email_data = {
        "from": message_info["from"],
        "to": message_info["to"],
        "subject": message_info["subject"],
        "date": message_info["date"],
        "body": parser.get_email_body(message_bytes)
    }
    return render_template("email.html", email=email_data)

if __name__ == "__main__":
    app.run(debug=True)
