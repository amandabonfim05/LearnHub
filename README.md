📒 Learning Management System

This project is a learning management system where students can publish summaries and documents they have authored, organized by themes.
All content is stored in a database. The system also uses a recommendation logic based on user preferences, suggesting summaries and documents that are likely of interest.

📖 Overview

Main features of the system:

User registration and login following LGPD and information security guidelines

Publish summaries and documents in PDF format (up to 10MB) with title, theme, description, and author

Browse and search for content by theme or document name

Recommendation system suggesting content based on user preferences

Organized development workflow using Trello: [Trello Board Link](https://trello.com/invite/b/680a3c6ef9fe3d508582bc66/ATTI849855f58c363f02d1c2086f48345afb81A2
 95E4/ssistema-de-aprendizado)

🛠️ Technologies Used

Flask (Python)

SQLite for database management

HTML, CSS, and JavaScript for frontend

PDF file handling and storage

🎯 Objectives

Allow students to publish and organize educational content

Enable personalized content recommendations

Ensure secure login and registration

Provide an intuitive and responsive interface for browsing, uploading, and viewing documents

📄 System Screens & Functionalities
Login Screen

Validate user credentials against the database

Required fields: Email and Password

Password length: 6–8 characters

Display clear error messages for invalid input or failed login

Responsive design @1024x728, white background, primary font: Roboto, secondary font: Open Sans

Registration Screen

Register new users with Name, Email, and Password

Validate input and enforce unique, valid data

Provide visual feedback for mandatory fields

Ensure security against bots and SQL injection

Main Screen

Display a list of available themes with thumbnails

Allow filtering by category or document name

Show title, theme, upload date, and author

Provide links to detailed content pages

Handle loading errors gracefully

Document Screen

Display selected document details and PDF content

Show author, theme, and upload date

Ensure only authorized documents are displayed

Maintain responsive and intuitive interface

Upload Screen

Allow users to submit new documents

Required information: Theme, Author, Description, PDF file

Display feedback on successful upload or errors

Limit file size to 10MB

Profile Screen

Show user profile information: Name, Photo, Number of summaries posted

Display uploaded summaries

Ensure security and privacy of user data

🚀 Future Improvements

Enable document editing and deletion

Implement advanced recommendation algorithms

Add more themes and categories

Integrate notifications for new content

📬 Contact

Developed by Amanda Bonfim

GitHub: @amandabonfim05

LinkedIn: www.linkedin.com/in/amanda-bonfim-9080b225b

Email: amandabonfim05@gmail.com
