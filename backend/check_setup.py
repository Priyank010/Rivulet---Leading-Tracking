#!/usr/bin/env python
"""
Quick script to check if database is set up correctly
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rivulet.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.db import connection
from django.core.management import execute_from_command_line

def check_database():
    """Check if database tables exist"""
    print("Checking database setup...")
    print("-" * 50)
    
    # Check if db.sqlite3 exists
    db_path = os.path.join(os.path.dirname(__file__), 'db.sqlite3')
    if not os.path.exists(db_path):
        print("❌ Database file (db.sqlite3) does not exist!")
        print("   Run: python manage.py migrate")
        return False
    else:
        print("✅ Database file exists")
    
    # Check if tables exist
    with connection.cursor() as cursor:
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        
        required_tables = ['accounts_user', 'django_migrations']
        missing_tables = [t for t in required_tables if t not in tables]
        
        if missing_tables:
            print(f"❌ Missing tables: {', '.join(missing_tables)}")
            print("   Run: python manage.py migrate")
            return False
        else:
            print("✅ Required tables exist")
            print(f"   Found {len(tables)} tables")
    
    # Check migrations
    from django.db.migrations.recorder import MigrationRecorder
    recorder = MigrationRecorder(connection)
    applied = recorder.applied_migrations()
    
    from accounts.models import User
    if 'accounts.0001_initial' not in applied:
        print("❌ Accounts migration not applied!")
        print("   Run: python manage.py migrate")
        return False
    else:
        print("✅ Accounts migration is applied")
    
    print("-" * 50)
    print("✅ Database setup looks good!")
    return True

if __name__ == '__main__':
    try:
        if not check_database():
            print("\n⚠️  Please run migrations:")
            print("   python manage.py makemigrations")
            print("   python manage.py migrate")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error checking database: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

