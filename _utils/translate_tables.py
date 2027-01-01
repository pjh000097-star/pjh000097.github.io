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


def fetch_tables_for_game(short, long_name, translate_text):
    url = f"https://bigjra.github.io/{long_name}/"
    print(f"Fetching {url} ...")
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
    except Exception as e:
        print(f"[WARN] Could not fetch {url}: {e}")
        return {}

    soup = BeautifulSoup(resp.text, "html.parser")
    sec_id = 0
    tables_by_sec = {}

    for el in soup.find_all(["h1", "h2", "table"]):
        # 사이트 상단 헤더/내비게이션/푸터 안의 제목은 카운트에서 제외
        if el.find_parent(["header", "nav", "footer"]):
            continue
        if el.name in ("h1", "h2"):
            sec_id += 1
        elif el.name == "table":
            if el.find_parent("table"):
                continue
            parent = el.parent
            target = (
                parent
                if parent
                and parent.name == "div"
                and any("table" in c for c in (parent.get("class") or []))
                else el
            )
            translated = translate_table_html(target, translate_text)
            tables_by_sec.setdefault(str(sec_id), []).append(translated)

    out_path = f"_utils/tables_{short}.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(tables_by_sec, f, ensure_ascii=False)
    total = sum(len(v) for v in tables_by_sec.values())
    print(f"Saved {total} translated tables across {sec_id} sections to {out_path}")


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
