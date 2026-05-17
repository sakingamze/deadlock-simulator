import threading
import time
import random
from datetime import datetime


LOG_FILE = "deadlock_log.txt"

stats = {
    "completed_threads": 0,
    "detected_deadlocks": 0,
    "total_threads": 0,
    "suspicious_events": 0,
    "blocked_processes": 0
}


def log(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    text = f"[{current_time}] {message}"
    print(text)

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def clear_log():
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("PYTHON DEADLOCK & SECURITY SIMULATOR LOG\n")
        file.write("=" * 50 + "\n")


def random_wait():
    time.sleep(random.randint(1, 3))


def coffman_info():
    print("\n--- COFFMAN KOŞULLARI ---")
    print("1. Mutual Exclusion: Kaynak aynı anda sadece bir process/thread tarafından kullanılabilir.")
    print("2. Hold and Wait: Process bir kaynağı tutarken başka bir kaynak bekler.")
    print("3. No Preemption: Kaynak zorla geri alınamaz.")
    print("4. Circular Wait: Process'ler dairesel şekilde birbirini bekler.")


def deadlock_scenario():
    log("\n--- 2 PROCESS / 2 RESOURCE DEADLOCK SCENARIO ---")

    file_system = threading.Lock()
    database = threading.Lock()

    def powershell_process():
        stats["total_threads"] += 1

        log("[INFO] powershell.exe requesting File System Access")
        file_system.acquire()
        log("[INFO] powershell.exe acquired File System Access")
        random_wait()

        log("[WARNING] powershell.exe waiting for Database Connection")
        stats["blocked_processes"] += 1
        database.acquire()

    def backup_service():
        stats["total_threads"] += 1

        log("[INFO] backup_service requesting Database Connection")
        database.acquire()
        log("[INFO] backup_service acquired Database Connection")
        random_wait()

        log("[WARNING] backup_service waiting for File System Access")
        stats["blocked_processes"] += 1
        file_system.acquire()

    t1 = threading.Thread(target=powershell_process, daemon=True)
    t2 = threading.Thread(target=backup_service, daemon=True)

    t1.start()
    t2.start()

    time.sleep(5)
    stats["detected_deadlocks"] += 1
    stats["suspicious_events"] += 1

    log("[ALERT] Deadlock detected between powershell.exe and backup_service")
    log("[ALERT] Suspicious resource lock behavior observed")


def no_deadlock_scenario():
    log("\n--- SAFE RESOURCE ORDER SCENARIO ---")

    file_system = threading.Lock()
    database = threading.Lock()

    def worker(process_name):
        stats["total_threads"] += 1

        log(f"[INFO] {process_name} requesting File System Access")
        with file_system:
            log(f"[INFO] {process_name} acquired File System Access")
            random_wait()

            log(f"[INFO] {process_name} requesting Database Connection")
            with database:
                log(f"[INFO] {process_name} acquired Database Connection")
                random_wait()

        stats["completed_threads"] += 1
        log(f"[INFO] {process_name} completed operation and released resources")

    t1 = threading.Thread(target=worker, args=("scanner_service",))
    t2 = threading.Thread(target=worker, args=("backup_service",))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    log("[INFO] Result: No deadlock occurred because resources were acquired in the same order")


def timeout_detection_scenario():
    log("\n--- TIMEOUT BASED DEADLOCK DETECTION ---")

    memory_block = threading.Lock()
    network_port = threading.Lock()

    def malware_process():
        stats["total_threads"] += 1

        log("[INFO] malware.exe requesting Memory Block")
        memory_block.acquire()
        log("[INFO] malware.exe acquired Memory Block")
        random_wait()

        log("[WARNING] malware.exe waiting for Network Port")
        acquired = network_port.acquire(timeout=2)

        if not acquired:
            stats["detected_deadlocks"] += 1
            stats["suspicious_events"] += 1
            stats["blocked_processes"] += 1

            log("[ALERT] malware.exe could not acquire Network Port")
            log("[ALERT] Possible denial-of-service or resource exhaustion behavior")
            memory_block.release()
            log("[INFO] malware.exe released Memory Block")
            return

        network_port.release()
        memory_block.release()
        stats["completed_threads"] += 1

    def scanner_service():
        stats["total_threads"] += 1

        log("[INFO] scanner_service requesting Network Port")
        network_port.acquire()
        log("[INFO] scanner_service acquired Network Port")
        random_wait()

        log("[WARNING] scanner_service waiting for Memory Block")
        acquired = memory_block.acquire(timeout=2)

        if not acquired:
            stats["detected_deadlocks"] += 1
            stats["suspicious_events"] += 1
            stats["blocked_processes"] += 1

            log("[ALERT] scanner_service could not acquire Memory Block")
            log("[ALERT] Suspicious lock behavior detected")
            network_port.release()
            log("[INFO] scanner_service released Network Port")
            return

        memory_block.release()
        network_port.release()
        stats["completed_threads"] += 1

    t1 = threading.Thread(target=malware_process)
    t2 = threading.Thread(target=scanner_service)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    log("[INFO] Result: Timeout mechanism detected suspicious deadlock behavior")


def three_process_deadlock_scenario():
    log("\n--- 3 PROCESS / 3 RESOURCE CIRCULAR WAIT SCENARIO ---")

    file_system = threading.Lock()
    database = threading.Lock()
    network_port = threading.Lock()

    def powershell_process():
        stats["total_threads"] += 1

        log("[INFO] powershell.exe requesting File System Access")
        file_system.acquire()
        log("[INFO] powershell.exe acquired File System Access")
        random_wait()

        log("[WARNING] powershell.exe waiting for Database Connection")
        stats["blocked_processes"] += 1
        database.acquire()

    def backup_service():
        stats["total_threads"] += 1

        log("[INFO] backup_service requesting Database Connection")
        database.acquire()
        log("[INFO] backup_service acquired Database Connection")
        random_wait()

        log("[WARNING] backup_service waiting for Network Port")
        stats["blocked_processes"] += 1
        network_port.acquire()

    def scanner_service():
        stats["total_threads"] += 1

        log("[INFO] scanner_service requesting Network Port")
        network_port.acquire()
        log("[INFO] scanner_service acquired Network Port")
        random_wait()

        log("[WARNING] scanner_service waiting for File System Access")
        stats["blocked_processes"] += 1
        file_system.acquire()

    t1 = threading.Thread(target=powershell_process, daemon=True)
    t2 = threading.Thread(target=backup_service, daemon=True)
    t3 = threading.Thread(target=scanner_service, daemon=True)

    t1.start()
    t2.start()
    t3.start()

    time.sleep(5)

    stats["detected_deadlocks"] += 1
    stats["suspicious_events"] += 1

    log("[ALERT] Circular wait detected among 3 processes")
    log("[ALERT] Potential system-level resource contention observed")


def dynamic_thread_test():
    log("\n--- DYNAMIC PROCESS SYNCHRONIZATION TEST ---")

    try:
        count = int(input("Process/thread sayısı giriniz: "))
    except ValueError:
        print("Geçersiz sayı.")
        return

    if count < 2:
        print("En az 2 process/thread girilmelidir.")
        return

    shared_resource = threading.Lock()

    def worker(process_number):
        stats["total_threads"] += 1
        process_name = f"worker_process_{process_number}"

        log(f"[INFO] {process_name} requesting Shared Security Log File")

        with shared_resource:
            log(f"[INFO] {process_name} acquired Shared Security Log File")
            random_wait()
            log(f"[INFO] {process_name} released Shared Security Log File")

        stats["completed_threads"] += 1

    threads = []

    for i in range(1, count + 1):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    log("[INFO] Result: Dynamic process synchronization completed successfully")


def show_statistics():
    print("\n--- EXECUTION SUMMARY ---")
    print(f"Total process/thread count: {stats['total_threads']}")
    print(f"Completed process/thread count: {stats['completed_threads']}")
    print(f"Detected deadlock count: {stats['detected_deadlocks']}")
    print(f"Suspicious event count: {stats['suspicious_events']}")
    print(f"Blocked process count: {stats['blocked_processes']}")


def menu():
    clear_log()

    while True:
        print("\n==============================")
        print("PYTHON DEADLOCK & SECURITY SIMULATOR")
        print("==============================")
        print("1 - Coffman koşullarını göster")
        print("2 - Deadlock oluşan senaryo")
        print("3 - Deadlock oluşmayan senaryo")
        print("4 - Timeout ile deadlock tespiti")
        print("5 - 3 process / 3 resource circular wait senaryosu")
        print("6 - Kullanıcıdan process/thread sayısı alarak test et")
        print("7 - İstatistikleri göster")
        print("0 - Çıkış")

        choice = input("Seçiminiz: ")

        if choice == "1":
            coffman_info()
        elif choice == "2":
            deadlock_scenario()
        elif choice == "3":
            no_deadlock_scenario()
        elif choice == "4":
            timeout_detection_scenario()
        elif choice == "5":
            three_process_deadlock_scenario()
        elif choice == "6":
            dynamic_thread_test()
        elif choice == "7":
            show_statistics()
        elif choice == "0":
            log("[INFO] Program sonlandırıldı.")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")


if __name__ == "__main__":
    menu()