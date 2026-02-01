import numpy as np
from scipy import signal
from config import logger


class ECGProcessor:
    def __init__(self, fs=250):
        self.fs = fs

    def preprocess(self, signal_raw, original_fs):
        if original_fs != self.fs:
            signal_raw = signal.resample(
                signal_raw,
                int(len(signal_raw) * self.fs / original_fs)
            )
        b, a = signal.butter(2, [0.5, 40], btype="bandpass", fs=self.fs)
        return signal.filtfilt(b, a, signal_raw)

    def detect_r_peaks(self, ecg):
        peaks, _ = signal.find_peaks(ecg, distance=0.25 * self.fs)
        return peaks

    def extract_features(self, peaks):
        if len(peaks) < 2:
            return {"bpm": 0, "hrv_sdnn": 0, "hrv_rmssd": 0}

        rr = np.diff(peaks) / self.fs
        bpm = 60 / np.mean(rr)
        sdnn = np.std(rr * 1000)
        rmssd = np.sqrt(np.mean(np.diff(rr * 1000) ** 2))

        return {
            "bpm": round(bpm, 1),
            "hrv_sdnn": round(sdnn, 1),
            "hrv_rmssd": round(rmssd, 1)
        }

    def classify(self, features):
        if features["bpm"] < 60:
            return "Bradycardia"
        if features["bpm"] > 100:
            return "Tachycardia"
        return "Normal"
