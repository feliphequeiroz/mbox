# AI Coding Instructions: Email & Contact Data Archive

## Codebase Overview

This workspace contains **personal data exports** from Google Takeout, not a software project. It's a structured archive of email and contact information for analysis or recovery.

### Directory Structure

- **`Todos os e-mails, incluindo Spam e Lixeira-002.mbox`** - Complete email archive in MBOX format (includes inbox, spam, trash)
- **`Takeout/E-mail/Configurações do usuário/Assinaturas.json`** - Gmail account settings (email signatures)
- **`Takeout 2/archive_browser.html`** - HTML index for browsing archived emails
- **`Takeout 3/Contatos/Starred in Android/Starred in Android.vcf`** - Contact list in VCF format (starred contacts)

## Data Formats

### MBOX Files
- **Format**: RFC 4155 mailbox format
- **Structure**: Plain text with email headers, body, and metadata
- **Key headers**: `From`, `Date`, `Subject`, `X-Gmail-Labels`, `X-GM-THRID`
- **Parsing note**: Messages start with `From ` line (with space), use for message boundary detection

### JSON (Signatures)
- **Structure**: `multipleSignatureEntry` array containing email signature templates
- **Fields**: `title` (signature name), `text` (signature body with formatting)

### VCF (Contacts)
- **Format**: vCard format for contact data
- **Common fields**: `FN` (full name), `EMAIL`, `TEL`, `ORG`, `ADR`

## Exploring the Archive

### Viewing Emails
```bash
# Preview first 50 emails
head -1000 "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"

# Search for emails by subject
grep "^Subject:" "Todos os e-mails, incluindo Spam e Lixeira-002.mbox" | head -20

# Count total messages (each starts with "From ")
grep -c "^From " "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"

# Find emails from specific sender
grep "^From: " "Todos os e-mails, incluindo Spam e Lixeira-002.mbox" | sort | uniq -c
```

### Viewing Contacts
```bash
# Display starred contacts
cat "Takeout 3/Contatos/Starred in Android/Starred in Android.vcf"
```

### HTML Archive Browser
- Open `Takeout 2/archive_browser.html` in a web browser for interactive email browsing

## Common AI Tasks

If processing or analyzing this data:

1. **MBOX parsing**: Treat message boundaries carefully (messages start with literal `From ` at line start)
2. **Metadata extraction**: Gmail labels are encoded in headers; decode using UTF-8 Q-encoding if present
3. **Data privacy**: This contains personal email/contacts - handle with appropriate discretion
4. **Character encoding**: UTF-8 with occasional MIME-encoded sections

## Developer Notes

- User email: `feliphe.queiroz@botconversa.com.br`
- Data export includes labels like "Caixa de entrada" (Inbox), "Categorias" (Categories)
- Multiple Takeout folders suggest incremental or repeated exports
- Last email in archive: November 11, 2025
