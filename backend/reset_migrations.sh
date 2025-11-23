#!/bin/bash
echo "Resetting database and migrations..."
rm -f db.sqlite3
echo "Database deleted."
echo ""
echo "Creating migrations..."
python manage.py makemigrations
echo ""
echo "Applying migrations..."
python manage.py migrate
echo ""
echo "Done! Database has been reset and migrations applied."

