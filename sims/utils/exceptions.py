"""Custom exception classes for the Student Information Management System.

Every error raised by the project inherits from SIMSError, so the menu can
catch all of them with one `except SIMSError`.
"""
class SIMSError(Exception):
    """Base class for every error raise by SIMS."""
    def __init__(self, message = "An Error occurred in SIMS"):
        self.message = message
        super().__init__(message)

class ValidationError(SIMSError):
    """Invalid input values (bad name, bad date, score out of range)"""


class DuplicateIDError(SIMSError):
    """An id or code that already exists (for example a second S0001)."""

class NotFoundError(SIMSError):
    """A student, teacher, course or department does not exist."""

class EnrollmentError(SIMSError):
    """Enrolment problem: course full, already enrolled, or not enrolled."""

class DependencyError(SIMSError):
    """Deletion blocked by related data (a department that still has courses)."""

class DataFileError(SIMSError):
    """File problem: cannot read or write, corrupted JSON, missing keys."""