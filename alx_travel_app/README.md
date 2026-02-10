# ALX Travel App Task 0

## Setup
1. Create virtual environment and install dependencies.
2. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate


   # ALX Travel App - Milestone 4: Payment Integration

## Overview

ALX Travel App is a Django-based travel booking platform. This milestone adds **Chapa payment integration**, allowing users to securely pay for bookings and receive confirmation emails.

---

## Features

- List and view travel listings
- Book trips with start/end dates
- Leave reviews on listings
- **Secure payment via Chapa API**
- Payment verification and status tracking
- Email confirmation after successful payment (Celery)

---

## Project Setup

### 1. Clone Repository

```bash
git clone https://github.com/stanleymaingi/alx_travel_app_0x02.git
cd alx_travel_app_0x02
