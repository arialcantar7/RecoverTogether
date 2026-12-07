# RecoverTogether
A social support application for injury recovery.

## Team Members
- Angelina Chavera
- Jose Alvarez
- Ariana Alcantar

## Project Description

RecoverTogether is a web application designed to help people recovering from injuries connect with others who have similar experiences. Users can share their experiences, ask questions, interact with community posts, and keep track of their recovery activities.

The goal is to provide a place where people can find support, exchange experiences, and stay organized throughout their recovery.

## Features

### User Accounts
- Create an account and log in.
- Access a personal account dashboard.
- Log out securely.

### Community Feed
- Share recovery experiences and questions.
- View posts from other users.
- Like posts.
- Comment on posts.
- Organize posts by injury category.

### Injury Categories
- Broken Bones
- Sports Injuries
- Sprains
- Surgery Recovery
- Muscle Injuries
- General Recovery

### Recovery Calendar and Activity Manager
- View a monthly calendar.
- Add appointments and activities.
- Edit and delete scheduled activities.
- Add descriptions and locations.
- Mark activities as completed.
- Filter activities by completion status.
- Organize appointments into categories, including doctor appointments, therapy, and personal activities.

### Recovery Journal
- Create personal journal entries.
- Record recovery experiences and progress.
- View previous entries.
- Delete journal entries.

### Emergency Contacts
- Save an emergency contact.
- Store the contact's name, relationship, phone number, and email.
- Update or delete emergency contact information.

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- GitHub and GitHub Codespaces

## Project Objectives

The purpose of RecoverTogether is to create a useful application that combines social interaction with personal recovery organization.

The project also provides experience with:
- Web application development.
- Database models and migrations.
- Create, Read, Update, and Delete (CRUD) operations.
- User authentication.
- Frontend and backend development.
- Team collaboration using Git and GitHub.
- Testing and debugging.

## Running the Project

1. Clone the GitHub repository.
2. Create and activate a Python virtual environment.
3. Install the required dependencies:

   `pip install -r requirements.txt`

4. Apply database migrations:

   `python manage.py migrate`

5. Start the development server:

   `python manage.py runserver`

6. Open `http://127.0.0.1:8000/` in your browser.

For GitHub Codespaces, start the server using:

`python manage.py runserver 0.0.0.0:8000`

Then open port 8000 in the Ports tab.

## Important Note

RecoverTogether is intended for peer support and personal organization. It does not replace professional medical advice, diagnosis, or treatment.