"""Parameterized database operations for the healthcare system."""

import sqlite3
from collections.abc import Mapping
from typing import Any

from database.db_connection import close_connection, get_connection


PATIENT_FIELDS = (
    "user_id",
    "name",
    "age",
    "gender",
    "height",
    "weight",
    "blood_group",
    "allergies",
    "medical_conditions",
    "family_history",
    "insurance_details",
)
DOCTOR_FIELDS = (
    "user_id",
    "name",
    "department",
    "qualification",
    "experience",
    "available_slots",
)
APPOINTMENT_FIELDS = (
    "patient_id",
    "doctor_id",
    "appointment_date",
    "appointment_time",
    "reason",
    "status",
    "notes",
)
MEDICAL_RECORD_FIELDS = (
    "patient_id",
    "doctor_id",
    "appointment_id",
    "diagnosis",
    "treatment",
    "prescription",
    "notes",
    "record_date",
)
BED_FIELDS = (
    "bed_number",
    "ward",
    "bed_type",
    "status",
    "patient_id",
    "admission_date",
    "discharge_date",
)
RESOURCE_FIELDS = (
    "resource_name",
    "resource_type",
    "total_quantity",
    "available_quantity",
    "unit",
    "last_updated",
)
PREDICTION_FIELDS = (
    "patient_id",
    "prediction_type",
    "predicted_result",
    "confidence_score",
    "model_name",
)


def _validated_data(
    data: Mapping[str, Any],
    allowed_fields: tuple[str, ...],
    required_fields: tuple[str, ...] = (),
) -> dict[str, Any]:
    """Validate input keys and return data in the approved column order."""
    if not isinstance(data, Mapping):
        raise TypeError("Data must be provided as a mapping.")

    unknown_fields = set(data) - set(allowed_fields)
    if unknown_fields:
        names = ", ".join(sorted(unknown_fields))
        raise ValueError(f"Unsupported field(s): {names}.")

    missing_fields = [field for field in required_fields if data.get(field) is None]
    if missing_fields:
        names = ", ".join(missing_fields)
        raise ValueError(f"Required field(s) missing: {names}.")

    return {field: data[field] for field in allowed_fields if field in data}


def _insert(
    table: str,
    data: Mapping[str, Any],
    allowed_fields: tuple[str, ...],
    required_fields: tuple[str, ...],
    operation: str,
) -> int | None:
    """Insert validated data and return the new row ID."""
    connection = get_connection()
    if connection is None:
        print(f"Unable to {operation}: database connection failed.")
        return None

    try:
        connection.execute("PRAGMA foreign_keys = ON")
        values = _validated_data(data, allowed_fields, required_fields)
        columns = ", ".join(values)
        placeholders = ", ".join("?" for _ in values)
        cursor = connection.execute(
            f"INSERT INTO {table} ({columns}) VALUES ({placeholders})",
            tuple(values.values()),
        )
        connection.commit()
        return cursor.lastrowid
    except (sqlite3.Error, TypeError, ValueError) as error:
        connection.rollback()
        print(f"Unable to {operation}: {error}")
        return None
    finally:
        close_connection(connection)


def _update(
    table: str,
    id_column: str,
    row_id: int,
    data: Mapping[str, Any],
    allowed_fields: tuple[str, ...],
    operation: str,
) -> bool:
    """Update an existing row using validated column names."""
    connection = get_connection()
    if connection is None:
        print(f"Unable to {operation}: database connection failed.")
        return False

    try:
        connection.execute("PRAGMA foreign_keys = ON")
        values = _validated_data(data, allowed_fields)
        if not values:
            raise ValueError("At least one field is required for an update.")

        assignments = ", ".join(f"{column} = ?" for column in values)
        parameters = (*values.values(), row_id)
        cursor = connection.execute(
            f"UPDATE {table} SET {assignments} WHERE {id_column} = ?",
            parameters,
        )
        connection.commit()
        return cursor.rowcount > 0
    except (sqlite3.Error, TypeError, ValueError) as error:
        connection.rollback()
        print(f"Unable to {operation}: {error}")
        return False
    finally:
        close_connection(connection)


def _delete(table: str, id_column: str, row_id: int, operation: str) -> bool:
    """Delete one row by its primary key."""
    connection = get_connection()
    if connection is None:
        print(f"Unable to {operation}: database connection failed.")
        return False

    try:
        connection.execute("PRAGMA foreign_keys = ON")
        cursor = connection.execute(
            f"DELETE FROM {table} WHERE {id_column} = ?", (row_id,)
        )
        connection.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        connection.rollback()
        print(f"Unable to {operation}: {error}")
        return False
    finally:
        close_connection(connection)


def _fetch_one(query: str, parameters: tuple[Any, ...], operation: str) -> sqlite3.Row | None:
    """Execute a parameterized query and return one row."""
    connection = get_connection()
    if connection is None:
        print(f"Unable to {operation}: database connection failed.")
        return None

    try:
        return connection.execute(query, parameters).fetchone()
    except sqlite3.Error as error:
        print(f"Unable to {operation}: {error}")
        return None
    finally:
        close_connection(connection)


def _fetch_all(
    query: str, parameters: tuple[Any, ...], operation: str
) -> list[sqlite3.Row]:
    """Execute a parameterized query and return all rows."""
    connection = get_connection()
    if connection is None:
        print(f"Unable to {operation}: database connection failed.")
        return []

    try:
        return connection.execute(query, parameters).fetchall()
    except sqlite3.Error as error:
        print(f"Unable to {operation}: {error}")
        return []
    finally:
        close_connection(connection)


def insert_user(username: str, email: str, password: str, role: str) -> int | None:
    """Insert a user and return the generated user ID."""
    return _insert(
        "users",
        {"username": username, "email": email, "password": password, "role": role},
        ("username", "email", "password", "role"),
        ("username", "email", "password", "role"),
        "insert user",
    )


def get_user_by_username(username: str) -> sqlite3.Row | None:
    """Return the user with the supplied username."""
    return _fetch_one(
        "SELECT * FROM users WHERE username = ?", (username,), "get user by username"
    )


def get_user_by_id(user_id: int) -> sqlite3.Row | None:
    """Return the user with the supplied ID."""
    return _fetch_one("SELECT * FROM users WHERE id = ?", (user_id,), "get user by ID")


def add_patient(patient_data: Mapping[str, Any]) -> int | None:
    """Insert a patient and return the generated patient ID."""
    return _insert(
        "patients", patient_data, PATIENT_FIELDS, ("user_id", "name"), "add patient"
    )


def update_patient(patient_id: int, patient_data: Mapping[str, Any]) -> bool:
    """Update a patient and report whether a matching row was changed."""
    return _update(
        "patients", "patient_id", patient_id, patient_data, PATIENT_FIELDS, "update patient"
    )


def delete_patient(patient_id: int) -> bool:
    """Delete a patient and report whether a matching row existed."""
    return _delete("patients", "patient_id", patient_id, "delete patient")


def get_patient(patient_id: int) -> sqlite3.Row | None:
    """Return a patient by ID."""
    return _fetch_one(
        "SELECT * FROM patients WHERE patient_id = ?", (patient_id,), "get patient"
    )


def get_all_patients() -> list[sqlite3.Row]:
    """Return all patients ordered by name and ID."""
    return _fetch_all("SELECT * FROM patients ORDER BY name, patient_id", (), "get patients")


def add_doctor(doctor_data: Mapping[str, Any]) -> int | None:
    """Insert a doctor and return the generated doctor ID."""
    return _insert(
        "doctors",
        doctor_data,
        DOCTOR_FIELDS,
        ("user_id", "name", "department"),
        "add doctor",
    )


def update_doctor(doctor_id: int, doctor_data: Mapping[str, Any]) -> bool:
    """Update a doctor and report whether a matching row was changed."""
    return _update(
        "doctors", "doctor_id", doctor_id, doctor_data, DOCTOR_FIELDS, "update doctor"
    )


def delete_doctor(doctor_id: int) -> bool:
    """Delete a doctor and report whether a matching row existed."""
    return _delete("doctors", "doctor_id", doctor_id, "delete doctor")


def get_doctor(doctor_id: int) -> sqlite3.Row | None:
    """Return a doctor by ID."""
    return _fetch_one(
        "SELECT * FROM doctors WHERE doctor_id = ?", (doctor_id,), "get doctor"
    )


def get_all_doctors() -> list[sqlite3.Row]:
    """Return all doctors ordered by name and ID."""
    return _fetch_all("SELECT * FROM doctors ORDER BY name, doctor_id", (), "get doctors")


def book_appointment(appointment_data: Mapping[str, Any]) -> int | None:
    """Book an appointment and return the generated appointment ID."""
    return _insert(
        "appointments",
        appointment_data,
        APPOINTMENT_FIELDS,
        ("patient_id", "doctor_id", "appointment_date", "appointment_time"),
        "book appointment",
    )


def update_appointment(
    appointment_id: int, appointment_data: Mapping[str, Any]
) -> bool:
    """Update an appointment and report whether a matching row was changed."""
    return _update(
        "appointments",
        "appointment_id",
        appointment_id,
        appointment_data,
        APPOINTMENT_FIELDS,
        "update appointment",
    )


def cancel_appointment(appointment_id: int) -> bool:
    """Mark an appointment as cancelled."""
    return _update(
        "appointments",
        "appointment_id",
        appointment_id,
        {"status": "cancelled"},
        APPOINTMENT_FIELDS,
        "cancel appointment",
    )


def get_appointments() -> list[sqlite3.Row]:
    """Return all appointments in chronological order."""
    return _fetch_all(
        """
        SELECT * FROM appointments
        ORDER BY appointment_date DESC, appointment_time DESC, appointment_id DESC
        """,
        (),
        "get appointments",
    )


def add_medical_record(record_data: Mapping[str, Any]) -> int | None:
    """Insert a medical record and return the generated record ID."""
    return _insert(
        "medical_records",
        record_data,
        MEDICAL_RECORD_FIELDS,
        ("patient_id",),
        "add medical record",
    )


def get_medical_records(patient_id: int) -> list[sqlite3.Row]:
    """Return all medical records for a patient."""
    return _fetch_all(
        """
        SELECT * FROM medical_records
        WHERE patient_id = ?
        ORDER BY record_date DESC, record_id DESC
        """,
        (patient_id,),
        "get medical records",
    )


def add_bed(bed_data: Mapping[str, Any]) -> int | None:
    """Insert a bed and return the generated bed ID."""
    return _insert(
        "beds", bed_data, BED_FIELDS, ("bed_number", "ward", "bed_type"), "add bed"
    )


def get_beds() -> list[sqlite3.Row]:
    """Return all beds ordered by ward and bed number."""
    return _fetch_all("SELECT * FROM beds ORDER BY ward, bed_number", (), "get beds")


def add_resource(resource_data: Mapping[str, Any]) -> int | None:
    """Insert a resource and return the generated resource ID."""
    return _insert(
        "resources",
        resource_data,
        RESOURCE_FIELDS,
        ("resource_name", "resource_type"),
        "add resource",
    )


def get_resources() -> list[sqlite3.Row]:
    """Return all resources ordered by type and name."""
    return _fetch_all(
        "SELECT * FROM resources ORDER BY resource_type, resource_name",
        (),
        "get resources",
    )


def save_prediction(prediction_data: Mapping[str, Any]) -> int | None:
    """Save a prediction and return the generated prediction ID."""
    return _insert(
        "prediction_history",
        prediction_data,
        PREDICTION_FIELDS,
        ("prediction_type", "predicted_result", "model_name"),
        "save prediction",
    )


def get_prediction_history(patient_id: int) -> list[sqlite3.Row]:
    """Return prediction history for a patient."""
    return _fetch_all(
        """
        SELECT * FROM prediction_history
        WHERE patient_id = ?
        ORDER BY created_at DESC, prediction_id DESC
        """,
        (patient_id,),
        "get prediction history",
    )
