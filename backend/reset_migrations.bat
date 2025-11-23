@echo off
echo Resetting database and migrations...
if exist db.sqlite3 del db.sqlite3
echo Database deleted.
echo.
echo Creating migrations...
python manage.py makemigrations
echo.
echo Applying migrations...
python manage.py migrate
echo.
echo Done! Database has been reset and migrations applied.
pause

