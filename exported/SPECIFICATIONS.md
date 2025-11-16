# Project Specifications

## 1. Project Overview

This project is a simple and fast Python application to analyze `.mbox` files. It provides a web interface to view and search emails from an `.mbox` file.

## 2. Features

*   Parse `.mbox` files to extract emails.
*   Display a list of emails in a clean and organized web interface.
*   View the full content of a single email.
*   Search and filter emails (future feature).

## 3. Technical Stack

*   **Backend:** Python, Flask
*   **Frontend:** HTML, CSS, JavaScript
*   **Mbox parsing:** Python's built-in `mailbox` library

## 4. Data Schema

The application will handle the following data for each email:

*   `id`: A unique identifier for each email (integer).
*   `from`: The sender's email address (string).
*   `to`: The recipient's email address (string).
*   `subject`: The email's subject (string).
*   `date`: The date the email was sent (string).
*   `body`: The plain text body of the email (string).

## 5. API Endpoints

The application will expose the following API endpoints:

*   `GET /`: Displays the main page with a list of emails.
*   `GET /email/<int:email_id>`: Displays the full content of a single email.
