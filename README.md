# Smart Product Recommendation and QR-Based Billing System

## Architecture
- Backend: Django 4 + Django REST Framework + SQLite3
- Frontend: HTML5/CSS3/Vanilla JS (Glassmorphism layout) with `html5-qrcode`
- ML Module: `scikit-learn` Cosine Similarity based on Product text (TF-IDF)
- Mobile App Wrapper: Android WebView Launcher with Mitmproxy cert support

## Running the Backend Locally
1. Activate the virtual environment:
   `.\venv\Scripts\activate` (Windows)
2. Run the secure development server:
   `python manage.py runsslserver 0.0.0.0:8000`
3. Access the web dashboard at `https://127.0.0.1:8000` or `https://localhost:8000`

## Initial Setup
- A default superuser is available:
  - **Username**: `admin`
  - **Password**: `admin`
- Log in via `https://localhost:8000/admin/` to manage products and generate QR codes.

## Android WebView Setup
- Open `MobileApp` directory in Android Studio.
- Build and run on an Emulator or physical device.
- Ensure the device has camera permissions.
- The WebView defaults to hitting `http://10.0.2.2:8000`. You can change this to your machine's IP address (e.g., `https://192.168.1.5:8000`) in `MainActivity.java` if testing with physical devices over Wi-Fi. It is already configured to accept self-signed certificates and user certs (mitmproxy).
