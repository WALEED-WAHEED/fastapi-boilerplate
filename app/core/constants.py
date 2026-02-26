"""
Application-level constants.

Note: Enums should be defined in their respective model files, not here.
This file is for app-wide fixed values only.
"""

# API Configuration
API_PREFIX = "/api"
API_VERSION = "v1"

# Pagination
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# Token Configuration
TOKEN_TYPE = "bearer"
TOKEN_ALGORITHM = "HS256"

# Error Messages
ERROR_INVALID_CREDENTIALS = "Invalid credentials"
ERROR_USER_NOT_FOUND = "User not found"
ERROR_USER_INACTIVE = "User is inactive"
ERROR_EMAIL_EXISTS = "Email already registered"
ERROR_TOKEN_EXPIRED = "Token has expired"
ERROR_TOKEN_INVALID = "Invalid token"

# Success Messages
MSG_USER_CREATED = "User created successfully"
MSG_LOGIN_SUCCESS = "Login successful"
