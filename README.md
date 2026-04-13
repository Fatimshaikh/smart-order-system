# Smart Order Management System (FastAPI Backend Project)

## Project Overview:

This project is a production-style backend system built using modern backend engineering practices. It simulates a real-world order management platform like those used in e-commerce systems. The system allows users to:
-Create users
-Add products
-Place orders
-Automatically manage inventory
-Process background tasks asynchronously

# Tech Stack Used
# Core Backend
FastAPI → High-performance REST API framework
Python → Main programming language

# Database Layer
PostgreSQL → Primary relational database
SQLAlchemy → ORM for database interaction

# Performance & Scalability
Redis → Caching system for faster API responses
RabbitMQ → Message broker for background task processing

# Deployment
Docker → Containerization of entire system
Docker Compose → Multi-service orchestration

#API Testing
Swagger UI (FastAPI built-in docs)
Postman (for manual testing)

# System Architecture

The project follows a layered, modular architecture:
Client (Browser/Postman)
        ↓
FastAPI (API Layer)
        ↓
Service Layer (Business Logic)
        ↓
Database Layer (PostgreSQL)

Additional components:

Redis → Handles caching of frequently accessed data
RabbitMQ → Handles background processing (async jobs)
Worker Service → Processes messages from RabbitMQ

# Key Features Implemented
# User Management
-Create users
-Store user credentials securely (hashed passwords)
-Retrieve user data
# Product Management
-Add products with price and stock
-Fetch product listings
-Cache product data using Redis for performance
# Order Management System
-Place orders for products
-Automatically reduce product stock
-Validate stock availability before order creation
-Prevent invalid orders using error handling

# Redis Caching System
-Frequently accessed product data is cached
-Reduces database load
-Improves API response speed significantly

# RabbitMQ Background Processing
-Orders are sent to the message queue after creation
-Worker service processes orders asynchronously

IT Simulates real-world systems like:
Email notifications
Shipping updates
Order tracking systems

