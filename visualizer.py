import argparse
import time
from datetime import datetime
from typing import List, Tuple

import matplotlib.pyplot as plt
import psutil


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="CPU Performance Visualizer")
    parser.add_argument("--duration", type=int, default=30, help="Sampling duration in seconds")
    parser.add_argument("--interval", type=float, default=0.5, help="Sampling interval in seconds")
    parser.add_argument(
        "--output",
        type=str,
        default="cpu_usage.png",
        help="Output PNG file path",
    )
    return parser.parse_args()


def sample_cpu(duration: int, interval: float) -> List[Tuple[float, float]]:
    samples: List[Tuple[float, float]] = []
    start = time.time()
    while (time.time() - start) < duration:
        timestamp = time.time() - start
        usage = psutil.cpu_percent(interval=interval)
        samples.append((timestamp, usage))
    return samples


def render_chart(samples: List[Tuple[float, float]], output: str) -> None:
    times = [t for t, _ in samples]
    values = [v for _, v in samples]

    plt.figure(figsize=(10, 4.5))
    plt.plot(times, values, color="#2b7cff", linewidth=2)
    plt.title("CPU Usage Over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("CPU Usage (%)")
    plt.ylim(0, 100)
    plt.grid(alpha=0.2)
    plt.tight_layout()

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    plt.figtext(0.99, 0.01, stamp, ha="right", fontsize=8, color="#666")
    plt.savefig(output, dpi=160)


def main() -> None:
    args = parse_args()
    if args.duration <= 0:
        raise SystemExit("--duration must be > 0")
    if args.interval <= 0:
        raise SystemExit("--interval must be > 0")

    samples = sample_cpu(args.duration, args.interval)
    if not samples:
        raise SystemExit("No samples collected.")
    render_chart(samples, args.output)
    print(f"Saved chart to {args.output}")


if __name__ == "__main__":
    main()
