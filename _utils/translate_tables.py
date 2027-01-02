import csv
import io
import json
import os
import re
import requests
from bs4 import BeautifulSoup, NavigableString

POKEAPI_BASE = "https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv"
CSV_FILES = [
    ("pokemon_species_names.csv", "pokemon_species_id"),
    ("move_names.csv", "move_id"),
    ("ability_names.csv", "ability_id"),
    ("item_names.csv", "item_id"),
    ("type_names.csv", "type_id"),
    ("nature_names.csv", "nature_id"),
]

UI_DICT = {
    "Pokemon": "포켓몬",
    "Pokémon": "포켓몬",
    "Ability": "특성",
    "Item": "도구",
    "Held Item": "지닌 도구",
    "Moves": "기술",
    "Nature": "성격",
    "Field": "필드",
    "Rate": "확률",
    "Odds": "확률",
    "Price": "가격",
    "Common": "흔함",
    "Uncommon": "보통",
    "Rare": "희귀",
    "Very Rare": "매우 희귀",
    "Morning": "아침",
    "Day": "낮",
    "Night": "밤",
    "Grass": "풀숲",
    "Water": "물 위",
    "Cave": "동굴",
    "Old Rod": "낡은낚싯대",
    "Good Rod": "좋은낚싯대",
    "Super Rod": "대단한낚싯대",
    "Headbutt": "박치기",
    "Rock Smash": "바위깨기",
    "Shadow Moves": "다크 기술",
    "Stat Details": "개체/노력치",
    "Mining Probabilities": "채굴 확률",
    "Pickup Odds": "픽업 확률",
    "Wild Pokemon Held Item Chances": "야생 포켓몬 지닌 도구 확률",
    "Encounters": "출현 포켓몬",
    "Single Battle": "싱글 배틀",
    "Double Battle": "더블 배틀",
    "Multi Battle": "멀티 배틀",
    "Random Field": "랜덤 필드",
    "Perfect": "필중",
    "Badges": "배지",
}

CUSTOM_DICT = {
    "Aevian": "에비안",
    "Pulse": "펄스",
    "Rift": "리프트",
}


def build_official_dict():
    en_to_ko = {}
    for filename, id_col in CSV_FILES:
        url = f"{POKEAPI_BASE}/{filename}"
        try:
            resp = requests.get(url, timeout=20)
            resp.raise_for_status()
            rows = csv.DictReader(io.StringIO(resp.text))
            by_id = {}
            for row in rows:
                lang = row.get("local_language_id")
                if lang in ("3", "9"):
                    by_id.setdefault(row[id_col], {})[lang] = row["name"].strip()
            for names in by_id.values():
                if "9" in names and "3" in names:
                    en_name = names["9"]
                    ko_name = names["3"]
                    if len(en_name) >= 3:
                        en_to_ko[en_name.lower()] = ko_name
        except Exception as e:
            print(f"[WARN] Failed to load {filename}: {e}")

    for k, v in {**UI_DICT, **CUSTOM_DICT}.items():
        en_to_ko[k.lower()] = v

    return en_to_ko


def compile_translator(en_to_ko):
    keys = sorted(en_to_ko.keys(), key=len, reverse=True)
    pattern = re.compile(
        r"(?<![A-Za-z])(" + "|".join(re.escape(k) for k in keys) + r")(?![A-Za-z])",
        re.IGNORECASE,
    )

    def translate_text(text):
        return pattern.sub(lambda m: en_to_ko.get(m.group(0).lower(), m.group(0)), text)

    return translate_text


def translate_table_html(tag, translate_text):
    for node in list(tag.descendants):
        if isinstance(node, NavigableString):
            if node.parent and node.parent.name in ("script", "style"):
                continue
            original = str(node)
            if original.strip():
                node.replace_with(translate_text(original))
    return str(tag)


def classify_table(header_lower, classes_str):
    if "mining probabilities" in header_lower:
        return "mine"
    if "pickup odds" in header_lower or "pickup_table" in classes_str:
        return "pickup"
    if "wild pokemon held item" in header_lower:
        return "wildheld"
    if "encounters: den #" in header_lower or "den_table" in classes_str:
        return "raid"
    if "encounters" in header_lower or "encounter" in header_lower:
        return "enc"
    if "tutor_table" in classes_str or "move tutor" in header_lower:
        return "tutor"
    if "shop" in classes_str or "mart" in header_lower or ("price" in header_lower and "item" in header_lower):
        return "shop"
    return "battle"


def fetch_tables_for_game(short, long_name, translate_text):
    url = f"https://bigjra.github.io/{long_name}/"
    print(f"Fetching {url} ...")
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
    except Exception as e:
        print(f"[WARN] Could not fetch {url}: {e}")
        return

    soup = BeautifulSoup(resp.text, "html.parser")
    entries = []

    for el in soup.find_all("table"):
        if el.find_parent("table") or el.find_parent(["header", "nav", "footer"]):
            continue

        parent = el.parent
        parent_classes = " ".join(parent.get("class") or []) if parent and parent.name == "div" else ""
        target = parent if "table" in parent_classes else el

        # 번역 전 원문 헤더 텍스트 추출 (매칭 키로 사용)
        thead = el.find("thead")
        if thead:
            raw_header = thead.get_text(" ", strip=True)
        else:
            first_tr = el.find("tr")
            raw_header = first_tr.get_text(" ", strip=True) if first_tr else el.get_text(" ", strip=True)[:150]

        header_lower = raw_header.lower()
        kind = classify_table(header_lower, parent_classes.lower())
        translated_html = translate_table_html(target, translate_text)

        # !raid는 Common/Rare 2개 표가 연속으로 나오므로 하나로 병합
        if kind == "raid" and entries and entries[-1]["kind"] == "raid":
            prev_den = re.search(r"den #\d+\s*\(\d+\s*badges?\)", entries[-1]["header"])
            curr_den = re.search(r"den #\d+\s*\(\d+\s*badges?\)", header_lower)
            if prev_den and curr_den and prev_den.group(0) == curr_den.group(0):
                entries[-1]["html"] += "\n\n" + translated_html
                continue

        entries.append({
            "kind": kind,
            "header": header_lower,
            "html": translated_html,
        })

    out_path = f"_utils/tables_{short}.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False)
    print(f"Saved {len(entries)} indexed tables to {out_path}")


def main():
    en_to_ko = build_official_dict()
    print(f"Loaded {len(en_to_ko)} official Korean terms.")
    translate_text = compile_translator(en_to_ko)

    games = {
        "reborn": "reborn",
        "rejuv": "rejuvenation",
        "deso": "desolation",
    }
    for short, long_name in games.items():
        if os.path.isdir(f"src/_raw/{short}"):
            fetch_tables_for_game(short, long_name, translate_text)


if __name__ == "__main__":
    main()
