
AskMe — Daily Prompt App

A simple web platform built with Flask where visitors suggest thought-provoking questions and an administrator reviews them before public release.

Screenshots


Home View
<img width="1318" height="677" alt="image" src="https://github.com/user-attachments/assets/f45622b2-fe56-4b92-8fcc-235fc384936d" />

Submit Form
<img width="1191" height="584" alt="image" src="https://github.com/user-attachments/assets/17475c98-43e1-4020-9644-6b1296ce9782" />

Moderation Panel
<img width="1518" height="716" alt="image" src="https://github.com/user-attachments/assets/7333dc5e-27ba-44e7-8813-3f4af4a7fcb2" />

Core Features

• Featured Prompt: Picks and shows one approved question at random on the landing page.
• Public Submission: Clean form for guests to propose new prompts for review.
• Approval Queue: Private dashboard for publishing or removing incoming ideas.

Technologies Used

• Server: Python, Flask, SQLAlchemy
• Storage: SQLite
• UI: HTML5, Bootstrap 5, Jinja2

Local Setup

1. Download the code:bash
git clone https://github.com/vbohun/askme.git
cd askme

2. Install packages:bash
pip install -r requirements.txt

3. Launch the server:bash
python app.py

Visit http://127.0.0.1:5000 in your browser.
