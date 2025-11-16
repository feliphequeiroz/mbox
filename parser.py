
import mailbox
import os

class MboxParser:
    def __init__(self, mbox_file_path):
        if not os.path.exists(mbox_file_path):
            raise FileNotFoundError(f"Error: {mbox_file_path} not found.")
        
        self.mbox_file_path = mbox_file_path
        self.index = self._build_index()

    def _build_index(self):
        """
        Builds an index of the mbox file.
        The index contains the headers and the start and end byte offsets of each message.
        """
        index = []
        mbox = mailbox.mbox(self.mbox_file_path)
        for i, message in enumerate(mbox):
            index.append({
                "id": i,
                "from": message["from"],
                "to": message["to"],
                "subject": message["subject"],
                "date": message["date"],
            })
        return index

    def get_messages(self, limit=None):
        """
        Returns messages from the index.
        """
        if limit:
            return self.index[:limit]
        return self.index

    def get_message(self, message_id):
        """
        Returns a single message from the index by its ID.
        """
        if 0 <= message_id < len(self.index):
            return self.index[message_id]
        return None

    def get_full_message(self, message_id):
        """
        Returns the full message object by its ID using the mbox keys.
        """
        mbox = mailbox.mbox(self.mbox_file_path)
        try:
            # mbox.get(key) is efficient and seeks to the right position
            key = mbox.keys()[message_id]
            return mbox.get(key)
        except IndexError:
            return None

    def get_email_body(self, message):
        """
        Extracts the body of an email message.
        """
        if message.is_multipart():
            for part in message.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))

                if content_type == "text/plain" and "attachment" not in content_disposition:
                    try:
                        return part.get_payload(decode=True).decode(errors='ignore')
                    except (UnicodeDecodeError, AttributeError):
                        return ""
        else:
            try:
                return message.get_payload(decode=True).decode(errors='ignore')
            except (UnicodeDecodeError, AttributeError):
                return ""

    def search_messages(self, query):
        """
        Yields messages from the index that match the query in the subject.
        NOTE: This only searches the pre-indexed subject line for speed.
        A full body search would require iterating through the file again.
        """
        query = query.lower()
        for message_info in self.index:
            subject = message_info['subject'] or ''
            if query in subject.lower():
                yield message_info


if __name__ == "__main__":
    mbox_file = "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"
    print("Building index...")
    parser = MboxParser(mbox_file)
    print(f"Index built. Found {len(parser.index)} messages.")
    
    print("\nFirst 5 messages:")
    for message in parser.get_messages(limit=5):
        print(f"  Subject: {message['subject']}")

    print("\nSearching for 'google':")
    for message in parser.search_messages('google'):
        print(f"  Found in subject: {message['subject']}")
