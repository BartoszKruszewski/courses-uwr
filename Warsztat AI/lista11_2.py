import time
import torch
import torch.multiprocessing as mp


def x(n: int) -> float:
    """
    Costly numerical function.
    """
    t = torch.randn(n)
    for _ in range(5):
        t = t * t + 1.0
    return t.sum().item()


def run_sequential(tasks: int, n: int) -> float:
    """
    Run function x sequentially.
    Returns execution time.
    """
    start = time.time()

    for _ in range(tasks):
        x(n)

    end = time.time()
    return end - start


def worker(n: int, out, idx: int):
    """
    Worker process.
    """
    out[idx] = x(n)


def run_multiprocessing(tasks: int, n: int, workers: int) -> float:
    """
    Run function x using multiprocessing.
    Returns execution time.
    """
    manager = mp.Manager()
    results = manager.list([None] * tasks)
    processes = []

    start = time.time()

    for i in range(workers):
        p = mp.Process(
            target=worker,
            args=(n, results, i)
        )
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    end = time.time()
    return end - start


if __name__ == "__main__":
    mp.set_start_method("spawn", force=True)

    TASKS = 8          # number of independent jobs
    N = 5_000_000      # cost of a single job
    WORKERS = 8        # number of processes

    t_seq = run_sequential(TASKS, N)
    t_mp = run_multiprocessing(TASKS, N, WORKERS)

    print("\n=== SUMMARY ===")
    print(f"Sequential:      {t_seq:.2f} s")
    print(f"Multiprocessing:{t_mp:.2f} s")
    print(f"Speedup:         {t_seq / t_mp:.2f}x")
