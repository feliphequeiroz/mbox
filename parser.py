
import os
import email
from email.parser import BytesHeaderParser
from email.policy import default as default_policy

class MboxParser:
    def __init__(self, mbox_file_path):
        if not os.path.exists(mbox_file_path):
            raise FileNotFoundError(f"Error: {mbox_file_path} not found.")
        
        self.mbox_file_path = mbox_file_path
        self.index = self._build_fast_index()

    def _build_fast_index(self):
        """
        Builds an index by quickly scanning for message boundaries ('From ')
        and parsing only the headers for each message. This is much faster
        for large files than using mailbox.mbox.
        """
        index = []
        parser = BytesHeaderParser(policy=default_policy)
        with open(self.mbox_file_path, 'rb') as f:
            message_starts = [0]
            while True:
                line = f.readline()
                if not line:
                    break
                if line.startswith(b'From '):
                    message_starts.append(f.tell())

            for i in range(len(message_starts) - 1):
                start = message_starts[i]
                end = message_starts[i+1]
                
                f.seek(start)
                # Skip the first 'From ' line to get to the headers
                f.readline()
                
                # Read a chunk of the message to get the headers
                header_chunk = f.read(end - f.tell())
                headers = parser.parsebytes(header_chunk)
                
                index.append({
                    "id": i,
                    "from": headers.get("From"),
                    "to": headers.get("To"),
                    "subject": headers.get("Subject"),
                    "date": headers.get("Date"),
                    "start_offset": start,
                    "end_offset": end,
                })
        return index

    def get_messages(self, limit=None):
        """Returns messages from the index."""
        if limit:
            return self.index[:limit]
        return self.index

    def get_message_info(self, message_id):
        """Returns a single message's info from the index by its ID."""
        if 0 <= message_id < len(self.index):
            return self.index[message_id]
        return None

    def get_full_message_bytes(self, message_id):
        """
        Returns the raw bytes of a full message by its ID using the index.
        """
        msg_info = self.get_message_info(message_id)
        if not msg_info:
            return None
        
        with open(self.mbox_file_path, 'rb') as f:
            f.seek(msg_info['start_offset'])
            # Skip the 'From ' line
            f.readline()
            return f.read(msg_info['end_offset'] - f.tell())

    def get_email_body(self, message_bytes):
        """
        Extracts the body of an email message from its bytes.
        """
        msg = email.message_from_bytes(message_bytes, policy=default_policy)
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))

                if content_type == "text/plain" and "attachment" not in content_disposition:
                    try:
                        return part.get_payload(decode=True).decode(errors='ignore')
                    except (UnicodeDecodeError, AttributeError):
                        return ""
        else:
            try:
                return msg.get_payload(decode=True).decode(errors='ignore')
            except (UnicodeDecodeError, AttributeError):
                return ""
        return ""

    def search_messages(self, query):
        """
        Yields messages from the index that match the query in the subject or from field.
        """
        query = query.lower()
        for message_info in self.index:
            subject = str(message_info['subject'] or '').lower()
            sender = str(message_info['from'] or '').lower()
            if query in subject or query in sender:
                yield message_info


if __name__ == "__main__":
    import time
    start_time = time.time()
    
    mbox_file = "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"
    print("Building index with new method...")
    parser = MboxParser(mbox_file)
    
    end_time = time.time()
    print(f"Index built in {end_time - start_time:.2f} seconds. Found {len(parser.index)} messages.")
    
    print("\n--- First 5 Messages (from index) ---")
    for msg_info in parser.get_messages(limit=5):
        print(f"  ID: {msg_info['id']}, Subject: {msg_info['subject']}")
