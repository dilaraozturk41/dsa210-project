import xml.etree.ElementTree as ET
import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/stardew_save_data.xml")
OUT_PATH = Path("data/processed/npc_features.csv")

# Stardew Valley'deki standart evlenilebilir adaylar (12 NPC)
MARRIAGEABLE_NPCS = {
    "Abigail", "Alex", "Elliott", "Emily", "Haley", "Harvey",
    "Leah", "Maru", "Penny", "Sam", "Sebastian", "Shane"
}

def _get_text(parent: ET.Element, tag: str, default=None):
    el = parent.find(tag)
    return el.text.strip() if el is not None and el.text is not None else default

def parse_stardew_save(xml_path: Path) -> pd.DataFrame:
    tree = ET.parse(xml_path)
    root = tree.getroot()

    # Ana oyuncunun <friendshipData> düğümünü bul
    friendship_node = root.find(".//player/friendshipData")
    if friendship_node is None:
        friendship_node = root.find(".//friendshipData")

    records = []
    if friendship_node is not None:
        for item in friendship_node.findall("item"):
            key_el = item.find("key/string")
            val_el = item.find("value/Friendship")
            if key_el is None or val_el is None or not key_el.text:
                continue

            npc_name = key_el.text.strip()
            points = int(_get_text(val_el, "Points", 0))
            gifts_this_week = int(_get_text(val_el, "GiftsThisWeek", 0))
            gifts_today = int(_get_text(val_el, "GiftsToday", 0))
            talked_today = _get_text(val_el, "TalkedToToday", "false").lower() == "true"
            status = _get_text(val_el, "Status", "Friendly")

            # Son hediye tarihi (XML'de varsa)
            last_gift_el = val_el.find("LastGiftDate")
            if last_gift_el is not None:
                year = _get_text(last_gift_el, "Year", "")
                season = _get_text(last_gift_el, "Season", "")
                day = _get_text(last_gift_el, "DayOfMonth", "")
                last_gift_date = f"Y{year}-{season}-{day}" if year else "none"
            else:
                last_gift_date = "none"

            records.append({
                "npc_name": npc_name,
                "friendship_points": points,
                "hearts": points // 250,
                "gift_count": gifts_this_week,
                "gifts_today": gifts_today,
                "talked_today": talked_today,
                "is_marriageable": npc_name in MARRIAGEABLE_NPCS,
                "status": status,
                "last_gift_date": last_gift_date,
            })

    df = pd.DataFrame(records)

    if df.empty:
        print("Uyarı: XML dosyasında friendshipData bulunamadı veya boş.")
        return df

    # 1. Tekrarlayan NPC kayıtlarını temizle
    df = df.drop_duplicates(subset=["npc_name"]).copy()

    # 2. Eksik değerleri doldur ve tipleri garantile
    df["friendship_points"] = df["friendship_points"].fillna(0).astype(int)
    df["hearts"] = df["hearts"].fillna(0).astype(int)
    df["gift_count"] = df["gift_count"].fillna(0).astype(int)
    df["gifts_today"] = df["gifts_today"].fillna(0).astype(int)
    df["talked_today"] = df["talked_today"].fillna(False).astype(bool)
    df["is_marriageable"] = df["is_marriageable"].fillna(False).astype(bool)
    df["status"] = df["status"].fillna("Friendly").astype(str)
    df["last_gift_date"] = df["last_gift_date"].fillna("none").astype(str)

    # Puanına göre büyükten küçüğe sırala
    df = df.sort_values("friendship_points", ascending=False).reset_index(drop=True)
    return df

if __name__ == "__main__":
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_clean = parse_stardew_save(RAW_PATH)
    df_clean.to_csv(OUT_PATH, index=False)
    print(f"Temiz veri kaydedildi: {OUT_PATH} ({len(df_clean)} NPC)")
    print(df_clean.head(10).to_string(index=False))