"""AddressBook: A class for storing and managing records."""

from collections import UserDict


class AddressBook(UserDict):
    """Stores and manages contact records."""

    def add_record(self, record):
        """Add a record to the address"""
        self.data[record.name.value] = record

    def find(self, name):
        """Find a record by name."""
        record = self.data.get(name, None)
        return record

    def delete(self, name):
        """Delete a record by name."""
        if name in self.data:
            del self.data[name]