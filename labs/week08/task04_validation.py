import os
import pandas as pd

INPUT_FILE = "data/study_space_observations.csv"
VALID_FILE = "data/task04_valid_observations.csv"
REJECTED_FILE = "data/task04_rejected_observations.csv"

APPROVED_TYPES = {
    "quiet": "quiet",
    "quiet_study": "quiet",
    "quiet zone": "quiet",
    "group": "group",
    "group_study": "group",
    "computer": "computer",
    "computer_lab": "computer",
    "lab": "computer",
    "cafe": "cafe",
    "reading_room": "reading_room",
    "outdoor": "outdoor",
}

MISSING_WORDS = ["", "n/a", "na", "none", "null", "nan", "-", "--"]


def is_empty(value):
    if value is None or pd.isna(value):
        return True
    text = str(value).strip().lower()
    return text in MISSING_WORDS


def clean_space_type(value):
    if is_empty(value):
        return "", False
    text = " ".join(str(value).strip().lower().split())
    if text in APPROVED_TYPES:
        return APPROVED_TYPES[text], True
    return str(value).strip(), False


def to_int_or_none(value):
    if is_empty(value):
        return None
    text = str(value).strip()
    if text.endswith(".0"):
        text = text[:-2]
    try:
        num = int(text)
        if str(num) == text.lstrip("+"):
            return num
        return None
    except ValueError:
        return None


def to_float_or_none(value, unit=""):
    if is_empty(value):
        return None
    text = str(value).strip().lower()
    if unit:
        text = text.replace(unit.lower(), "").strip()
    try:
        return float(text)
    except ValueError:
        return None


def is_valid_date(value):
    if is_empty(value):
        return False
    text = str(value).strip()
    parts = text.split("-")
    if len(parts) != 3:
        return False
    y, m, d = parts
    if not (len(y) == 4 and len(m) == 2 and len(d) == 2):
        return False
    try:
        pd.to_datetime(text, format="%Y-%m-%d")
        return True
    except Exception:
        return False


def check_row(row, row_number):
    reasons = []

    obs_id = "" if is_empty(row.get("observation_id")) else str(row.get("observation_id")).strip()
    space_id = "" if is_empty(row.get("space_id")) else str(row.get("space_id")).strip()
    obs_date = "" if is_empty(row.get("observed_date")) else str(row.get("observed_date")).strip()

    if obs_id == "":
        reasons.append("missing observation_id")
    if space_id == "":
        reasons.append("missing space_id")
    if not is_valid_date(obs_date):
        reasons.append("invalid observed_date")

    # Part A: space_type
    clean_type, type_ok = clean_space_type(row.get("space_type"))
    if not type_ok:
        reasons.append(f"unrecognized space_type '{row.get('space_type')}'")

    # Part B: numbers and rules
    hour = to_int_or_none(row.get("hour"))
    if hour is None:
        reasons.append("invalid hour")
    elif hour < 0 or hour > 23:
        reasons.append("hour out of 0-23")

    capacity = to_int_or_none(row.get("seat_capacity"))
    if capacity is None:
        reasons.append("invalid seat_capacity")
    elif capacity <= 0:
        reasons.append("seat_capacity must be > 0")

    occupied = to_int_or_none(row.get("occupied_seats"))
    if occupied is None:
        reasons.append("invalid occupied_seats")
    else:
        if occupied < 0:
            reasons.append("occupied_seats < 0")
        if capacity is not None and capacity > 0 and occupied > capacity:
            reasons.append("occupied_seats > seat_capacity")

    # Optional noise_db
    noise_raw = row.get("noise_db")
    if not is_empty(noise_raw):
        noise = to_float_or_none(noise_raw, "db")
        if noise is None:
            reasons.append("invalid noise_db")
        elif noise < 20 or noise > 100:
            reasons.append("noise_db out of 20-100")
    else:
        noise = None

    # Optional temperature_c
    temp_raw = row.get("temperature_c")
    if not is_empty(temp_raw):
        temp = to_float_or_none(temp_raw, "c")
        if temp is None:
            reasons.append("invalid temperature_c")
        elif temp < 15 or temp > 40:
            reasons.append("temperature_c out of 15-40")
    else:
        temp = None

    clean_record = {
        "observation_id": obs_id,
        "space_id": space_id,
        "space_type": clean_type,
        "observed_date": obs_date,
        "hour": hour,
        "occupied_seats": occupied,
        "seat_capacity": capacity,
        "noise_db": noise,
        "temperature_c": temp,
        "source_row": row_number,
    }
    return reasons, clean_record


def test_boundaries():
    tests = [
        ("1. occupied=0, cap>0", True, {"observation_id": "T1", "space_id": "S1", "space_type": "quiet", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": 0, "seat_capacity": 20, "noise_db": 45, "temperature_c": 22}),
        ("2. occupied==cap", True, {"observation_id": "T2", "space_id": "S1", "space_type": "quiet", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": 20, "seat_capacity": 20, "noise_db": 45, "temperature_c": 22}),
        ("3. negative occupied", False, {"observation_id": "T3", "space_id": "S1", "space_type": "quiet", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": -1, "seat_capacity": 20, "noise_db": 45, "temperature_c": 22}),
        ("4. occupied > cap", False, {"observation_id": "T4", "space_id": "S1", "space_type": "quiet", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": 25, "seat_capacity": 20, "noise_db": 45, "temperature_c": 22}),
        ("5. missing noise", True, {"observation_id": "T5", "space_id": "S1", "space_type": "quiet", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": 10, "seat_capacity": 20, "noise_db": "", "temperature_c": 22}),
        ("6. noise < 20", False, {"observation_id": "T6", "space_id": "S1", "space_type": "quiet", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": 10, "seat_capacity": 20, "noise_db": 15, "temperature_c": 22}),
        ("7. unknown category", False, {"observation_id": "T7", "space_id": "S1", "space_type": "unknown_zone", "observed_date": "2026-10-05", "hour": 10, "occupied_seats": 10, "seat_capacity": 20, "noise_db": 45, "temperature_c": 22}),
    ]

    print("\n--- Boundary Tests ---")
    for name, expected_valid, sample in tests:
        reasons, _ = check_row(sample, -1)
        is_valid = len(reasons) == 0
        status = "PASS" if is_valid == expected_valid else "FAIL"
        print(f"{status}: {name} -> {reasons}")


def main():
    df = pd.read_csv(INPUT_FILE, dtype=str, keep_default_na=False)

    # Same duplicate rule as Task 3 (keep first)
    df = df.drop_duplicates().copy()
    if "observation_id" in df.columns:
        df = df.drop_duplicates(subset=["observation_id"], keep="first").copy()

    print("Unique observations:", len(df))

    # Part A simple report
    before_list = list(df["space_type"]) if "space_type" in df.columns else []
    after_list = []
    unrecognized = []
    affected = 0

    for val in before_list:
        cleaned, ok = clean_space_type(val)
        after_list.append(cleaned)
        if not ok:
            if val not in unrecognized:
                unrecognized.append(val)
            affected += 1
        elif str(val).strip() != cleaned:
            affected += 1

    print("Before space_type:", sorted(set(before_list)))
    print("After space_type:", sorted(set(after_list)))
    print("Unrecognized:", unrecognized)
    print("Affected rows:", affected)

    valid_rows = []
    rejected_rows = []

    for i, row in df.iterrows():
        row_num = i + 2
        reasons, record = check_row(row, row_num)
        if len(reasons) > 0:
            rejected_rows.append({
                "observation_id": record["observation_id"],
                "source_row": row_num,
                "reason": "; ".join(reasons),
            })
        else:
            valid_rows.append(record)

    os.makedirs(os.path.dirname(VALID_FILE), exist_ok=True)
    pd.DataFrame(valid_rows).to_csv(VALID_FILE, index=False)
    pd.DataFrame(rejected_rows).to_csv(REJECTED_FILE, index=False)

    print("Valid rows:", len(valid_rows))
    print("Rejected rows:", len(rejected_rows))

    test_boundaries()


if __name__ == "__main__":
    main()
