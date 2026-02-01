import sqlite3
import json, zlib
import numpy as np
import pandas as pd
from config import logger


class ECGDatabase:
    def __init__(self, path="ecg_data.sqlite"):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._create_tables()
        logger.info("Database initialized")

    def _create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id TEXT,
                patient_name TEXT,
                bpm REAL,
                hrv_sdnn REAL,
                hrv_rmssd REAL,
                classification TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS signals (
                session_id INTEGER,
                time BLOB,
                voltage BLOB,
                r_peaks BLOB
            )
        """)
        self.conn.commit()

    def insert_session(self, patient_id, name, features, classification,
                       time, voltage, peaks):
        self.cursor.execute("""
            INSERT INTO sessions
            (patient_id, patient_name, bpm, hrv_sdnn, hrv_rmssd, classification)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            patient_id, name,
            features["bpm"],
            features["hrv_sdnn"],
            features["hrv_rmssd"],
            classification
        ))
        sid = self.cursor.lastrowid

        def pack(x):
            return zlib.compress(json.dumps(x.tolist()).encode())

        self.cursor.execute("""
            INSERT INTO signals VALUES (?, ?, ?, ?)
        """, (sid, pack(time), pack(voltage), pack(peaks)))

        self.conn.commit()

    def close(self):
        self.conn.close()
        logger.info("Database closed")
