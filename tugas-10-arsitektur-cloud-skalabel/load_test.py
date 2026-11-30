import argparse
import statistics
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.error import URLError
from urllib.request import urlopen


def send_request(url: str, timeout: float = 5.0) -> tuple[str, float, bool]:
    start = time.perf_counter()
    try:
        with urlopen(url, timeout=timeout) as resp:
            status = resp.status
            text = resp.read().decode("utf-8", errors="replace").strip()
            elapsed_ms = (time.perf_counter() - start) * 1000
            if status != 200:
                return f"HTTP_{status}", elapsed_ms, False
            # Format diharapkan: "Ditangani oleh instance: app1"
            if ":" in text:
                instance_id = text.split(":", 1)[1].strip()
            else:
                instance_id = text
            return instance_id, elapsed_ms, True
    except URLError as exc:
        elapsed_ms = (time.perf_counter() - start) * 1000
        return f"ERROR({exc.reason})", elapsed_ms, False
    except Exception as exc:
        elapsed_ms = (time.perf_counter() - start) * 1000
        return f"ERROR({type(exc).__name__})", elapsed_ms, False


def main():
    parser = argparse.ArgumentParser(description="Load test sederhana untuk simulasi LB")
    parser.add_argument("--url", default="http://localhost:8080/", help="Target URL")
    parser.add_argument("--requests", type=int, default=300, help="Total request")
    parser.add_argument("--concurrency", type=int, default=30, help="Jumlah thread konkuren")
    parser.add_argument("--timeout", type=float, default=5.0, help="Timeout per request (detik)")
    args = parser.parse_args()

    counts = Counter()
    failures = Counter()
    latencies = []

    wall_start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        futures = [pool.submit(send_request, args.url, args.timeout) for _ in range(args.requests)]
        for fut in as_completed(futures):
            label, elapsed_ms, ok = fut.result()
            latencies.append(elapsed_ms)
            if ok:
                counts[label] += 1
            else:
                failures[label] += 1

    total_sec = time.perf_counter() - wall_start
    success_total = sum(counts.values())
    fail_total = sum(failures.values())

    print("=== HASIL LOAD TEST ===")
    print(f"Target URL      : {args.url}")
    print(f"Total Request   : {args.requests} (Concurrency: {args.concurrency})")
    print(f"Sukses / Gagal  : {success_total} / {fail_total}")
    print(f"Total Durasi    : {total_sec:.2f} s ({args.requests / total_sec:.2f} req/s)")

    if latencies:
        sorted_lat = sorted(latencies)
        p95_idx = min(int(len(sorted_lat) * 0.95), len(sorted_lat) - 1)
        print(f"Latensi Avg/Min/Max : {statistics.mean(latencies):.2f} ms / {min(latencies):.2f} ms / {max(latencies):.2f} ms")
        print(f"Latensi P95         : {sorted_lat[p95_idx]:.2f} ms")

    print("\n--- Distribusi per Instance ---")
    for inst in sorted(counts.keys()):
        pct = (counts[inst] / success_total * 100) if success_total else 0.0
        print(f"  {inst}: {counts[inst]} ({pct:.1f}%)")

    if failures:
        print("\n--- Detail Kegagalan ---")
        for err, cnt in failures.items():
            print(f"  {err}: {cnt}")


if __name__ == "__main__":
    main()