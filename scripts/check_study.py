"""Run from anywhere with Python 3.10+. Add --torch for small CPU checks."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def check_days():
    seen = {}
    for file in sorted(ROOT.glob("[0-9][0-9]-*/*.ipynb")):
        notebook = json.loads(file.read_text(encoding="utf-8"))
        for cell in notebook["cells"]:
            text = "".join(cell["source"])
            if cell["cell_type"] != "markdown":
                continue
            for day in re.findall(r"^## (D[0-9]{2}) · ", text, re.M):
                require(day not in seen, f"Duplicate {day} in {file}")
                seen[day] = file.relative_to(ROOT).as_posix()
    expected = {f"D{i:02}" for i in range(1, 46)}
    require(set(seen) == expected, f"Missing or unexpected days: {set(seen) ^ expected}")
    guide = (ROOT / "STUDY.md").read_text(encoding="utf-8")
    for day, path in sorted(seen.items()):
        require(f"[{day}]({path})" in guide, f"Check STUDY.md link for {day} in {path}")
    print(f"Verified {len(seen)} daily sections in {len(set(seen.values()))} notebooks.")


def check_torch():
    import torch
    from torch import nn
    from copy import deepcopy

    torch.manual_seed(42)
    model = nn.Sequential(nn.Linear(10, 5), nn.ReLU(), nn.Linear(5, 1))
    require(sum(p.numel() for p in model.parameters()) == 61, "D01 parameter count")
    for b in (1, 13):
        pred = model(torch.randn(b, 10))
        require(pred.shape == (b, 1) and pred.squeeze(-1).shape == (b,), "D02 batch axis")
    z = torch.zeros(2, 1, requires_grad=True)
    nn.BCEWithLogitsLoss()(z, torch.tensor([[0.], [1.]])).backward()
    torch.testing.assert_close(z.grad, torch.tensor([[.25], [-.25]]))
    x = torch.tensor(2., requires_grad=True)
    (x ** 2).backward()
    (3 * x).backward()
    require(x.grad.item() == 7, "D08 accumulation")
    checkpoint = deepcopy(model.state_dict())
    with torch.no_grad():
        model[0].weight.add_(1.)
    model.load_state_dict(checkpoint)
    torch.testing.assert_close(model[0].weight, checkpoint["0.weight"])
    probe = nn.Dropout(0.5).eval()
    values = torch.ones(5)
    torch.testing.assert_close(probe(values), values)
    print("Passed CPU checks for shapes, BCE, gradients, restoration and evaluation mode.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--torch", action="store_true", help="also test basic PyTorch operations")
    args = parser.parse_args()
    check_days()
    if args.torch:
        check_torch()
