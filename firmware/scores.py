# ハイスコアの保存(本体のフラッシュに scores.json として保存)
import json

FILE = "scores.json"
_data = None


def _load():
    global _data
    if _data is None:
        try:
            with open(FILE) as f:
                _data = json.load(f)
        except (OSError, ValueError):
            _data = {}
    return _data


def best(name):
    return _load().get(name, 0)


def submit(name, score):
    d = _load()
    if score > d.get(name, 0):
        d[name] = score
        _save()
        return True
    return False


def reset():
    global _data
    _data = {}
    _save()


def _save():
    try:
        with open(FILE, "w") as f:
            json.dump(_data, f)
    except OSError:
        pass
