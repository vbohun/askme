
AskMe — Question of the Day

AskMe is a lightweight web application built with Python and Flask where users can submit questions or ideas, and an administrator reviews and moderates them before they appear on the main page.

Key Features

• Random Question Display: Shows a random approved question/idea on the home page.
• User Submissions: Simple form allowing visitors to submit new ideas for review.
• Admin Moderation Panel: Dedicated interface to approve (move to the main table) or reject pending submissions.

Tech Stack

• Backend: Python, Flask, Flask-SQLAlchemy
• Database: SQLite
• Frontend: HTML5, Bootstrap 5, Jinja2 Templates

Installation & Setup

1. Clone the repository:bash
git clone https://github.com/vbohun/askme.git
cd askme
2. Install dependencies:bash
pip install -r requirements.txt

3. Run the application:bash
python app.py

Open your browser and go to http://127.0.0.1:5000.
