@echo off
echo Starting E-Commerce Flask Application...
echo.
echo Installing requirements...
pip install -r requirements.txt
echo.
echo Starting the application...
echo Access at: http://localhost:5000
echo Register as Customer or Seller to get started
echo Press Ctrl+C to stop
echo.
python app.py
pause