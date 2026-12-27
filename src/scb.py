"""Small helpers for SCB's statistical database (PxWeb API v2).

fetch()          downloads one query, or reads it from a cached file if it already exists.
jsonstat_to_df() turns a JSON-stat 2 response into a long pandas table.
"""
import json
import time
from pathlib import Path

import pandas as pd
import requests

BASE = "https://statistikdatabasen.scb.se/api/v2"
FALSE_ERROR_TRIES = 6       # SCB sometimes wrongly answers "Non-existent table" (seen as 400 and 404)
FALSE_ERROR_PAUSE = 10      # seconds between those retries


def _false_missing_table(r):
    """True if SCB answered "Non-existent table" for a table that exists (a known, temporary SCB error)."""
    return r.status_code in (400, 404) and "non-existent table" in r.text.lower()


def _send(send):
    """Call send() until SCB gives a real answer.

    Retries a false "Non-existent table" up to FALSE_ERROR_TRIES times with a FALSE_ERROR_PAUSE second
    pause, and rate limits / server errors (429, 5xx) up to 6 times with a growing pause.
    Prints SCB's message and raises if the last answer is still an error.
    """
    false_tries = server_tries = 0
    while True:
        r = send()
        if _false_missing_table(r) and false_tries < FALSE_ERROR_TRIES - 1:
            false_tries += 1
            time.sleep(FALSE_ERROR_PAUSE)
        elif r.status_code in (429, 500, 502, 503, 504) and server_tries < 5:
            server_tries += 1
            time.sleep(10 * server_tries)       # SCB rate limit or server hiccup: wait and retry
        else:
            break
    if not r.ok:
        print(f"SCB request failed with {r.status_code}. SCB's message: {r.text[:500]}")
        raise RuntimeError(f"{r.status_code}: {r.text[:500]}")
    return r


def metadata(table):
    """Metadata (variables and their codes) for an SCB table. Needs the network."""
    r = _send(lambda: requests.get(f"{BASE}/tables/{table}/metadata", params={"lang": "sv"}, timeout=60))
    return r.json()


def codelist(href):
    """A code list linked from a table's metadata (e.g. an aggregation of partner countries)."""
    return _send(lambda: requests.get(href, timeout=60)).json()


def fetch(table, selection, file):
    """Return the JSON-stat response for one query on an SCB table.

    If `file` exists it is read and nothing is downloaded. Otherwise the query is sent,
    and the response is saved to `file` before it is returned.

    `selection` maps variable code -> list of value codes, e.g. {"Tid": ["2025"], ...}.
    It can also be a function that returns that dict; it is then only called when a
    download is needed (useful when building it needs a metadata request).
    """
    file = Path(file)
    if file.exists():
        return json.loads(file.read_text(encoding="utf-8"))

    if callable(selection):
        selection = selection()
    body = {"selection": [{"variableCode": var, "valueCodes": list(codes)}
                          for var, codes in selection.items()]}
    r = _send(lambda: requests.post(f"{BASE}/tables/{table}/data",
                                    params={"lang": "sv", "outputFormat": "json-stat2"},
                                    json=body, timeout=180))
    js = r.json()
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(js), encoding="utf-8")
    return js


def jsonstat_to_df(js):
    """One row per cell: one column per dimension (holding codes), plus `value` and `status`."""
    codes = []
    for dim in js["id"]:
        cat = js["dimension"][dim]["category"]
        idx = cat.get("index") or list(cat["label"])
        codes.append(sorted(idx, key=idx.get) if isinstance(idx, dict) else idx)
    df = pd.MultiIndex.from_product(codes, names=js["id"]).to_frame(index=False)
    for col in ["value", "status"]:
        x = js.get(col) or {}
        if isinstance(x, dict):                  # sparse form: {"position": value}
            x = {int(k): v for k, v in x.items()}
        df[col] = pd.Series(x, dtype="float64" if col == "value" else "object")
    return df


def labels(js, dim):
    """Code -> label for one dimension of a JSON-stat response (labels stripped of spaces)."""
    return {code: name.strip() for code, name in js["dimension"][dim]["category"]["label"].items()}
