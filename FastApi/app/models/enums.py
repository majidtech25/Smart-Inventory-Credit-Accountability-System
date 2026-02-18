import enum

class UserRole(str, enum.Enum):
    employer = "employer"
    manager = "manager"
    employee = "employee"
