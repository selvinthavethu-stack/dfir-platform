from detector import detect_threat
from responder import isolate_system
from forensics import take_snapshot, collect_logs, create_investigation_env

def main():
    print("🚀 DFIR System Started...\n")

    if detect_threat():
        isolate_system()
        take_snapshot()
        collect_logs()
        create_investigation_env()
    else:
        print("No action needed.")

if __name__ == "__main__":
    main()