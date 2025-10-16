"""Файл - с вспомогательными функциями"""

import hashlib
import hmac
import urllib.parse
from typing import List, Dict
import json
import os

from settings.settings import BOT_TOKEN


# Простой in-memory стор результатов викторины
_QUIZ_RESULTS: List[Dict] = []
_RESULTS_FILE = os.environ.get("QUIZ_RESULTS_FILE", "quiz_results.json")


def add_quiz_result(name: str, score: str, time_str: str = "") -> None:
    # Пропускаем сохранение, если уже есть запись с тем же именем и результатом
    for item in _QUIZ_RESULTS:
        if item.get("name") == name and item.get("score") == score:
            return

    # Добавляем вверх списка; можно ограничить длину
    _QUIZ_RESULTS.append({
        "name": name,
        "score": score,
        "time": time_str,
    })
    try:
        save_quiz_results()
    except Exception:
        # Логировать при необходимости
        pass


def get_quiz_results() -> List[Dict]:
    # Возвращаем копию, отсортированную по score (по убыванию), затем по времени (если задано)
    def score_key(item: Dict) -> int:
        # ожидаемый формат "X/3" -> берем X
        try:
            return int(str(item.get("score", "0/0")).split("/")[0])
        except Exception:
            return 0

    return sorted(list(_QUIZ_RESULTS), key=score_key, reverse=True)


def load_quiz_results() -> None:
    """Загружает результаты из JSON-файла в память."""
    global _QUIZ_RESULTS
    if not os.path.exists(_RESULTS_FILE):
        _QUIZ_RESULTS = []
        return
    try:
        with open(_RESULTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict) and isinstance(data.get("players"), list):
            _QUIZ_RESULTS = [
                {
                    "name": str(p.get("name", "")),
                    "score": str(p.get("score", "")),
                    "time": str(p.get("time", "")),
                }
                for p in data["players"]
                if p.get("name") and p.get("score")
            ]
        elif isinstance(data, list):
            _QUIZ_RESULTS = [
                {
                    "name": str(p.get("name", "")),
                    "score": str(p.get("score", "")),
                    "time": str(p.get("time", "")),
                }
                for p in data
                if p.get("name") and p.get("score")
            ]
        else:
            _QUIZ_RESULTS = []
    except Exception:
        _QUIZ_RESULTS = []


def save_quiz_results() -> None:
    """Сохраняет текущие результаты в JSON-файл."""
    data = {"players": get_quiz_results()}
    tmp_path = f"{_RESULTS_FILE}.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, _RESULTS_FILE)


def _bot_secret_key() -> bytes:
    return hashlib.sha256((BOT_TOKEN or "").encode()).digest()


def validate_init_data(init_data_raw: str) -> bool:
    """Проверка подписи initData согласно документации Telegram Web Apps."""
    if not init_data_raw:
        return False
    parsed = urllib.parse.parse_qs(init_data_raw, keep_blank_values=True)
    hash_value = parsed.pop('hash', [None])[0]
    if not hash_value:
        return False
    data_check_string = '\n'.join(f"{k}={v[0]}" for k, v in sorted(parsed.items()))
    calculated_hash = hmac.new(_bot_secret_key(), msg=data_check_string.encode(), digestmod=hashlib.sha256).hexdigest()
    return hmac.compare_digest(calculated_hash, hash_value)