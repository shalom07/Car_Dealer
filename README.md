Shalom Rides 🚗✨
Shalom Rides is a full‑stack Django web application designed for a premium car dealership. It combines a modern, black‑and‑gold branded interface with robust backend features to deliver a seamless experience for both customers and administrators.

📌 Features
Car Listings: Display detailed information about cars, including images, price, year, and description.

Rental & Purchase Flows: Customers can rent or purchase vehicles with clear checkout forms.

Video Showroom: Integrated video showcase for immersive car presentations.

Messaging System: Threaded chat history, reply forms, and notification badges for proactive communication.

User Authentication: Registration, login, password reset, and personalized dashboards.

Admin Panel Enhancements: Search, filters, and extended models for efficient management.

Contact Form: Customers can send inquiries directly to the admin.

Responsive Design: Built with Bootstrap for mobile‑friendly layouts.

🛠️ Tech Stack
Backend: Django (Models, Views, ORM, Authentication)

Frontend: HTML, CSS, Bootstrap, JavaScript

Database: SQLite (default) or PostgreSQL/MySQL for production

Media Handling: Django MEDIA_URL and MEDIA_ROOT for car images and uploads

⚙️ Setup Instructions
Clone the repository:

bash
git clone https://github.com/yourusername/shalom-rides.git
cd shalom-rides
Create and activate a virtual environment:

bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
Install dependencies:

bash
pip install -r requirements.txt
Apply migrations:

bash
python manage.py makemigrations
python manage.py migrate
Run the development server:

bash
python manage.py runserver
Access the site at http://127.0.0.1:8000/.

📂 Project Structure
cars/ → App for car models, rentals, purchases

users/ → Authentication and user dashboards

templates/ → HTML templates with black/gold branding

static/ → CSS, JS, and assets

media/ → Uploaded car images and showroom videos

🚀 Roadmap
Add payment gateway integration (e.g., PayPal, M‑Pesa).

Implement notification badges for new contact messages.

Enhance admin dashboard with analytics and reporting.

Deploy to production (Heroku, AWS, or DigitalOcean).

👤 Author
Developed by Shalom — passionate about building scalable, user‑friendly Django applications with strong branding and seamless workflows.
