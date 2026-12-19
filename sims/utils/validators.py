"""Validator: every input rule of the project lives here.

All methods are static (the class stores no data) and raise ValidationError
with a message that tells the user what to do. No regular expressions are
used; only simple string methods.
"""

import math 
import string
import unicodedata
from datetime import date, datetime

from utils.exceptions import ValidationError
from utils.constants import (
    MIN_SCORE, MAX_SCORE, NAME_MIN_LEN, NAME_MAX_LEN, MIN_AGE, MAX_AGE,
    VALID_GENDERS, MIN_CREDITS, MAX_CREDITS, MIN_CAPACITY, MAX_CAPACITY,
    COURSE_NAME_MAX_LEN,
)

DIGITS = "0123456789"
UPPER = string.ascii_uppercase

def _all_digits(text):
    """True if text is not empty and contains only the characters 0-9."""
    return text != "" and all(ch in DIGITS for ch in text)


def _is_letter(ch):
    """Letters of any language, including the vowel and tone marks that Khmer,
    Thai and accented names need (Unicode categories L* and M*)."""
    return unicodedata.category(ch)[0] in ("L", "M")


def _all_upper_letters(text):
    """True if text is not empty and contains only capital letters A-Z."""
    return text != "" and all(ch in UPPER for ch in text)


class Validator:
    """Static validation methods. Each returns the cleaned value."""

    @staticmethod
    def clean_text(value, fiele_name= "Value"):
        """Return value trimmed. Reject non-text and empty text."""
        if not isinstance(value, str):
            raise ValueError(f"{fiele_name} must be text.")
        text = value.strip()
        if text == "":
            raise ValidationError(f"{fiele_name} can not be empty")
        return text
    @staticmethod
    def validate_name(name, field_name = "Name"):
        """Letters (any language), spaces, hyphens; 2 to 50 long."""  
        text = Validator.clean_text(name, field_name)
        text = " ".join(text.split())
        if len(text) < NAME_MIN_LEN or len(text) > NAME_MAX_LEN:
            raise ValidationError(
                f"{field_name} must be {NAME_MIN_LEN} to {NAME_MAX_LEN} character long"
            
            )
        for ch in text:
            if not (_is_letter(ch) or ch in "-"):
                raise ValidationError(f"{field_name} can contain only letters")
            return text
