- Modularized Database Operations
→ Moved all SQL logic into helper functions like fetch_all_users(), insert_user(), etc.
→ This keeps route handlers clean and focused.
- Added init_db() Function
→ Centralized table creation logic.
→ Ensures the users table is created only once at startup.
- Used Parameterized SQL Queries
→ Replaced unsafe string interpolation with ? placeholders.
→ Prevents SQL injection vulnerabilities.
- Simplified Route Handlers
→ Each route now calls a helper function.
→ Improves readability and makes testing easier.
- Consistent RESTful Endpoints
→ Standardized routes like /users, /user/<id>, /search, /login.
→ Easier to understand and integrate with frontend or API clients.
- Added Input Validation in Routes
→ Checked for required fields in POST and PUT requests.
→ Returns 400 Bad Request if data is missing.
- Improved Response Formatting
→ Used jsonify() for consistent JSON responses.
→ Added status codes like 201 Created, 404 Not Found.
- Single File Structure Maintained
→ All logic kept in one file (app.py) as requested.
→ No external modules or folders used.
- Renamed Functions for Clarity
→ e.g., create_user() → insert_user()
→ Clear distinction between route handler and DB logic.
- Added if __name__ == '__main__' Block
→ Ensures the app runs only when executed directly.
→ Supports future testing or modular imports.
