"""Create the SQLite schema for the healthcare management system."""

import sqlite3

from database.db_connection import close_connection, get_connection


def create_users_table(connection: sqlite3.Connection) -> None:
    """Create the users table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK (role IN ('patient', 'doctor', 'admin')),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


def create_patients_table(connection: sqlite3.Connection) -> None:
    """Create the patients table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            name TEXT NOT NULL,
            age INTEGER CHECK (age >= 0),
            gender TEXT,
            height REAL CHECK (height > 0),
            weight REAL CHECK (weight > 0),
            blood_group TEXT,
            allergies TEXT,
            medical_conditions TEXT,
            family_history TEXT,
            insurance_details TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
        """
    )


def create_doctors_table(connection: sqlite3.Connection) -> None:
    """Create the doctors table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS doctors (
            doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            qualification TEXT,
            experience INTEGER CHECK (experience >= 0),
            available_slots TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
        """
    )


def create_appointments_table(connection: sqlite3.Connection) -> None:
    """Create the appointments table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS appointments (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor_id INTEGER NOT NULL,
            appointment_date TEXT NOT NULL,
            appointment_time TEXT NOT NULL,
            reason TEXT,
            status TEXT NOT NULL DEFAULT 'scheduled'
                CHECK (status IN ('scheduled', 'completed', 'cancelled')),
            notes TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (patient_id)
                ON DELETE CASCADE,
            FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id)
                ON DELETE CASCADE,
            UNIQUE (doctor_id, appointment_date, appointment_time)
        )
        """
    )


def create_medical_records_table(connection: sqlite3.Connection) -> None:
    """Create the medical records table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS medical_records (
            record_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor_id INTEGER,
            appointment_id INTEGER,
            diagnosis TEXT,
            treatment TEXT,
            prescription TEXT,
            notes TEXT,
            record_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (patient_id)
                ON DELETE CASCADE,
            FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id)
                ON DELETE SET NULL,
            FOREIGN KEY (appointment_id) REFERENCES appointments (appointment_id)
                ON DELETE SET NULL
        )
        """
    )


def create_beds_table(connection: sqlite3.Connection) -> None:
    """Create the hospital beds table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS beds (
            bed_id INTEGER PRIMARY KEY AUTOINCREMENT,
            bed_number TEXT NOT NULL UNIQUE,
            ward TEXT NOT NULL,
            bed_type TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'available'
                CHECK (status IN ('available', 'occupied', 'reserved', 'maintenance')),
            patient_id INTEGER,
            admission_date TEXT,
            discharge_date TEXT,
            FOREIGN KEY (patient_id) REFERENCES patients (patient_id)
                ON DELETE SET NULL
        )
        """
    )


def create_resources_table(connection: sqlite3.Connection) -> None:
    """Create the hospital resources table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS resources (
            resource_id INTEGER PRIMARY KEY AUTOINCREMENT,
            resource_name TEXT NOT NULL,
            resource_type TEXT NOT NULL,
            total_quantity INTEGER NOT NULL DEFAULT 0 CHECK (total_quantity >= 0),
            available_quantity INTEGER NOT NULL DEFAULT 0
                CHECK (available_quantity >= 0 AND available_quantity <= total_quantity),
            unit TEXT,
            last_updated TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            UNIQUE (resource_name, resource_type)
        )
        """
    )


def create_prediction_history_table(connection: sqlite3.Connection) -> None:
    """Create the prediction history table."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS prediction_history (
            prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            prediction_type TEXT NOT NULL,
            predicted_result TEXT NOT NULL,
            confidence_score REAL CHECK (
                confidence_score >= 0.0 AND confidence_score <= 1.0
            ),
            model_name TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (patient_id) REFERENCES patients (patient_id)
                ON DELETE SET NULL
        )
        """
    )


def initialize_database() -> None:
    """Create all application tables in a single transaction."""
    connection = get_connection()
    if connection is None:
        print("Database initialization failed: connection could not be established.")
        return

    try:
        connection.execute("PRAGMA foreign_keys = ON")
        create_users_table(connection)
        create_patients_table(connection)
        create_doctors_table(connection)
        create_appointments_table(connection)
        create_medical_records_table(connection)
        create_beds_table(connection)
        create_resources_table(connection)
        create_prediction_history_table(connection)
        connection.commit()
        print("Database tables initialized successfully.")
    except sqlite3.Error as error:
        connection.rollback()
        print(f"Database initialization failed: {error}")
    finally:
        close_connection(connection)
