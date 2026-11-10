# Baseline v1.0

Initial SCM laboratory baseline.

- Modular Python console application with five sample students.
- Highest, lowest and average score utilities with input validation.
- Standard-library tests and dependency-free installation.
- README and SCM workflow instructions.

Expected demonstration: highest 94, lowest 68, average 80.00.

Annotated Git tag v1.0 is published as a GitHub Release:
https://github.com/LOYERINC/scm-student-manager/releases/tag/v1.0

# Maintenance v1.1

- Fixed the empty-list console crash.
- Added standard-library Student dataclass validation and safe record loading.
- Added median, student count and readable table output.
- Refactored sample creation and console formatting; added typed APIs/docstrings.
- Expanded regression tests to 11; added Python 3.12/3.13/3.15 CI matrix.
- Changed STUDENTS entries from dictionaries to immutable Student instances.
  Existing score helpers continue to support legacy score dictionaries.
