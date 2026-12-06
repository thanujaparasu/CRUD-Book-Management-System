# Library Resource Management System

## Exercise: Django MVT – CRUD Operations

**Title:** Library Resource Management System

**Aim:** To develop a simple Library Resource Management System using Django MVT architecture and perform CRUD operations using Django ORM.

## Problem Statement

Create a Django web application to manage library resources. The application allows users to add, view, update, and delete library resource records.

## Model Details

Create a `LibraryResource` model with the following fields:

1. `resource_name` – CharField
2. `author_name` – CharField
3. `category` – CharField
4. `rental_fee` – IntegerField
5. `is_available` – BooleanField

The model also contains an automatically generated primary key.

## Tasks Performed

1. Created a Django project and an application.
2. Defined the `LibraryResource` model.
3. Performed database migrations using Django ORM.
4. Implemented the Create operation to add library resources.
5. Implemented the Read operation to display all resources.
6. Implemented the Update operation to modify resource details.
7. Implemented the Delete operation to remove resource records.
8. Configured URL routing and HTML templates.
9. Tested CRUD operations in the browser.

## Technologies Used

- Python
- Django
- Django ORM
- SQLite
- HTML
- CSS

# Library Resource Management System

## Exercise: Django MVT – CRUD Operations

**Title:** Library Resource Management System

**Aim:** To develop a simple Library Resource Management System using Django MVT architecture and perform CRUD operations using Django ORM.

## Problem Statement

Create a Django web application to manage library resources. The application allows users to add, view, update, and delete library resource records.

## Model Details

Create a `LibraryResource` model with the following fields:

1. `resource_name` – CharField
2. `author_name` – CharField
3. `category` – CharField
4. `rental_fee` – IntegerField
5. `is_available` – BooleanField

The model also contains an automatically generated primary key.

## Tasks Performed

1. Created a Django project and an application.
2. Defined the `LibraryResource` model.
3. Performed database migrations using Django ORM.
4. Implemented the Create operation to add library resources.
5. Implemented the Read operation to display all resources.
6. Implemented the Update operation to modify resource details.
7. Implemented the Delete operation to remove resource records.
8. Configured URL routing and HTML templates.
9. Tested CRUD operations in the browser.

## Technologies Used

- Python
- Django
- Django ORM
- SQLite
- HTML
- CSS

## Sample Records

The database contains library resources from different categories, including Fiction, Biography, Productivity, Finance, History, and Programming.

## How to Run the Project

1. Install Python.
2. Install Django:

   `pip install django`

3. Apply migrations:

   `python manage.py migrate`

4. Start the development server:

   `python manage.py runserver`

5. Open `http://127.0.0.1:8000/` in your browser.

## Expected Result

A working Django MVT application that performs Create, Read, Update, and Delete operations on library resource records using Django ORM.