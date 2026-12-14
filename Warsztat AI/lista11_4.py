import torch
from torch.profiler import profile, record_function, ProfilerActivity


# ---------- PRZED ----------
def level_3(x):
    y = torch.randn(1000)
    return (x + y).sum().item()


def level_2(x):
    total = 0.0
    for _ in range(50):
        total += level_3(x)
    return total


def level_1():
    result = 0.0
    for _ in range(100):
        x = torch.randn(1000)
        result += level_2(x)
    return result


# ---------- PO ----------
def level_1_opt():
    # wszystkie losowania naraz zamiast 100 + 5000 malych alokacji
    x = torch.randn(100, 1000)
    y = torch.randn(100 * 50, 1000)
    # sum(x + y) po 50 powtorzeniach = 50 * sum(x) + sum(y)
    # -> bez petli, bez tensora x + y, jedno .item() na koncu
    return (50 * x.sum() + y.sum()).item()


def run(fn, name):
    with profile(
        activities=[ProfilerActivity.CPU],
        record_shapes=True,
        profile_memory=True
    ) as prof:
        with record_function(name):
            fn()

    print(prof.key_averages().table(sort_by="cpu_time_total", row_limit=20))


if __name__ == "__main__":
    run(level_1, "bzdurny_pipeline")
    run(level_1_opt, "zoptymalizowany_pipeline")
