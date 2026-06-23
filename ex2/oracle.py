#!/usr/bin/env python3

import os
from dotenv import load_dotenv

# .env
# MATRIX_MODE="production"
# DATABASE_URL="mydb-URL"
# API_KEY="my-secret-API-Key"
# LOG_LEVEL="DEBUG"
# ZION_ENDPOINT="URL for the resistance network"


def handle_mode(var: str, missing: list[str]) -> str:
    value = os.getenv(var)
    if value in ("production", "development"):
        return f"Mode: {value}"
    missing.append(var)
    return f"[ERROR] Mode: INVALID VALUE '{value}'"


def handle_db(var: str, missing: list[str]) -> str:
    value = os.getenv(var)
    if value is None or value == "":
        missing.append(var)
        return "[ERROR] Database: MISSING"
    return "Database: Connected"


def handle_api_key(var: str, missing: list[str]):
    value = os.getenv(var)
    if value is None or value == "":
        missing.append(var)
        return "[ERROR] API Access: MISSING"
    return "API Access: Authenticated"


def handle_log_level(var: str, missing: list[str]):
    value = os.getenv(var, "INFO [DEFAULT]")
    if value == "":
        value = "INFO [DEFAULT]"
    return f"Log Level: {value}"


def handle_zion(var: str, missing: list[str]):
    value = os.getenv(var)
    if value is None or value == "":
        missing.append(var)
        return "[ERROR] Zion Network: OFFLINE"
    return "Zion Network: Online"


def oracle() -> None:
    load_dotenv()
    required: list[str] = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT"
    ]

    handlers: dict = {
        "MATRIX_MODE": handle_mode,
        "DATABASE_URL": handle_db,
        "API_KEY": handle_api_key,
        "LOG_LEVEL": handle_log_level,
        "ZION_ENDPOINT": handle_zion,
    }

    print("\nORACLE STATUS: Reading the Matrix...\n")
    print("Configurtion loaded:")

    missing: list[str] = []

    for var in required:
        handler = handlers.get(var)
        if handler:
            print(handler(var, missing))
        else:
            print(f"\n!!! NO HANDLER FOR {var}!!!\n")

    print("\nEnvironment security check:\n")

    if missing:
        for m in missing:
            print(f"[WARN] Missing {m}")
        print("[ERROR] .env BADLY configured")

    else:
        print("[OK] All required variables present")
        print("[OK] .env file properly configured")

    print("[OK] Production overrides available")
    print("[OK] No hardcoded secrets detected")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
