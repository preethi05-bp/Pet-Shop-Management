# Pet Shop Management System

A web-based application developed using **Python and Django** to simplify pet shop operations and provide customers with a convenient online shopping experience.

The system allows customers to browse available pets and products, manage their shopping carts, place orders, and track their purchases. It also provides administrators with tools to manage products, inventory, customers, and orders through a centralized platform.

## About the Project

The Pet Shop Management System is designed to bring the essential operations of a pet shop into a single digital platform.

Managing pets, products, customer details, and orders manually can be time-consuming and difficult to maintain. This application simplifies these activities by providing an organized system where customers can explore available products and manage their purchases with ease.

On the administrative side, the system helps manage product information, monitor stock availability, handle customer orders, and maintain records efficiently.

Built using Django's Model-View-Template (MVT) architecture, the application focuses on simplicity, usability, and efficient data management.

## Key Features

- **User Authentication:** Secure user registration, login, and profile management.
- **Pet & Product Catalog:** Browse available pets and products with images, descriptions, and pricing.
- **Category Management:** Organize pets and products into different categories for easier browsing.
- **Shopping Cart:** Add products, update quantities, and view the total price before checkout.
- **Order Management:** Place orders, view order history, and track order status.
- **Favorites:** Save preferred pets and products for easy access later.
- **Inventory Management:** Manage product details and monitor stock availability.
- **Admin Dashboard:** Provides administrative access to manage users, products, inventory, and customer orders.

  ## Technologies Used

The project is developed using the following technologies:

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| SQLite | Database management |
| HTML5 | Structure of web pages |
| CSS3 | Styling and page layout |
| Bootstrap | Responsive user interface |
| JavaScript | Frontend interactivity |

### Development Tools
- Visual Studio Code
- Git and GitHub
- Web Browser (Google Chrome)

## Application Architecture

The application follows Django's **Model-View-Template (MVT)** architecture, which separates data management, application logic, and user interface components.

- **Model:** Manages application data and database operations using Django ORM.
- **View:** Handles user requests, processes application logic, and communicates with the database.
- **Template:** Displays dynamic web pages using HTML, CSS, Bootstrap, and JavaScript.

This architecture helps maintain a structured codebase, simplifies development, and makes the application easier to maintain and extend.

## Getting Started

Follow the steps below to download and run the project on your local machine.

### Prerequisites

Make sure the following are installed:

- Python 3.8 or above
- pip (Python package manager)
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Pet-Shop-Management-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

### 8. Open the Application

Open your browser and visit:

http://127.0.0.1:8000/

Project Structure:

<img width="720" height="112" alt="1" src="https://github.com/user-attachments/assets/06dbc845-f9f4-4152-abfa-c3b0b3fde31a" />

<img width="660" height="378" alt="2" src="https://github.com/user-attachments/assets/7b8d6d6c-0a08-4507-bad7-c3ef5e07a34e" />

<img width="274" height="427" alt="3" src="https://github.com/user-attachments/assets/23b8610d-4d8e-45eb-8e01-a93a3bce528b" />

<img width="189" height="474" alt="4" src="https://github.com/user-attachments/assets/0a3d6521-e192-4138-856a-9e98efd9d427" />

<img width="513" height="422" alt="5" src="https://github.com/user-attachments/assets/af055c5c-20d3-4378-9454-417c592c66dc" />

ER model:

<img width="917" height="136" alt="ER 1" src="https://github.com/user-attachments/assets/a869de2f-2dda-48b7-8298-1ce7e876c39a" />

<img width="970" height="136" alt="ER 2" src="https://github.com/user-attachments/assets/ec732573-825e-4f2b-93cf-3ba00fa5b0b1" />

<img width="370" height="136" alt="ER 3" src="https://github.com/user-attachments/assets/52e29ed5-fede-4dab-932f-f7ab1d3b1098" />

## Future Enhancements

The Pet Shop Management System can be further improved by introducing additional features to make the platform more efficient, accessible, and user-friendly.

Some possible future enhancements include:

- **Online Payment Integration:** Introduce secure online payment options for a smoother checkout experience.
- **Mobile Application:** Develop a mobile application to make the platform accessible on smartphones.
- **Delivery Tracking:** Enable customers to track their orders during the delivery process.
- **Customer Support:** Integrate a chatbot or live support feature to assist customers with their queries.
- **Personalized Recommendations:** Suggest relevant pets and products based on customer preferences.
- **Advanced Reports:** Provide detailed sales, inventory, and order reports for better management.

These enhancements can help expand the system's capabilities and improve the overall experience for both customers and administrators.

## Conclusion

The Pet Shop Management System provides a centralized platform for managing pet shop activities through a simple and user-friendly web application.

By combining Django's backend capabilities with a responsive frontend, the project simplifies product browsing, shopping cart management, order processing, and administrative operations.

This project demonstrates how web technologies can be used to improve everyday business operations through an organized and accessible digital solution.

## License

This project is licensed under the [MIT License](LICENSE).

