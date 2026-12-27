from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd


MARRIAGEABLE = {
    "Abigail", "Alex", "Elliott", "Emily", "Haley", "Harvey",
    "Leah", "Maru", "Penny", "Sam", "Sebastian", "Shane",
}

TIER_MAP = {
    "love": 2.0, "loved": 2.0,
    "like": 1.0, "liked": 1.0,
    "neutral": 0.0,
    "dislike": -1.0, "disliked": -1.0,
    "hate": -2.0, "hated": -2.0,
}


def find_project_root(start=None) -> Path:
    start = (start or Path(__file__).resolve().parent).resolve()
    for p in [start, *start.parents]:
        if (p / "data" / "raw" / "stardew_save_data.xml").exists():
            return p
    return Path.cwd().resolve()


def local_tag(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def find_child(elem, name: str):
    if elem is None:
        return None
    for ch in elem:
        if local_tag(ch.tag) == name:
            return ch
    return None


def child_text(elem, name: str, default=None):
    ch = find_child(elem, name)
    if ch is None or ch.text is None:
        return default
    return ch.text.strip()


def first_value_text(elem, default=None):
    if elem is None:
        return default
    if elem.text and elem.text.strip():
        return elem.text.strip()
    for sub in elem:
        if sub.text and sub.text.strip():
            return sub.text.strip()
    return default


def parse_save_xml(xml_path: Path) -> tuple[pd.DataFrame, list[dict]]:
    tree = ET.parse(xml_path)
    root = tree.getroot()

    player = next((el for el in root.iter() if local_tag(el.tag) == "player"), None)
    if player is None:
        raise ValueError("XML içinde <player> düğümü bulunamadı.")

    # 1) <giftedItems>: kümülatif toplam hediye sayısı
    cumulative_gifts: dict[str, int] = {}
    gifted_records: list[dict] = []

    gifted_node = find_child(player, "giftedItems")
    if gifted_node is not None:
        for outer_item in gifted_node:
            if local_tag(outer_item.tag) != "item":
                continue
            npc = first_value_text(find_child(outer_item, "key"))
            val_el = find_child(outer_item, "value")
            if not npc or val_el is None:
                continue

            total = 0
            found_inner = False

            # Durum 1: <value><SerializableDictionary...><item>...</item></SerializableDictionary...></value>
            for inner_container in val_el:
                for inner_item in inner_container:
                    if local_tag(inner_item.tag) == "item":
                        found_inner = True
                        item_key = first_value_text(find_child(inner_item, "key"), "")
                        v_txt = first_value_text(find_child(inner_item, "value"), "0")
                        try:
                            cnt = int(float(v_txt))
                        except ValueError:
                            cnt = 0
                        total += cnt
                        gifted_records.append({
                            "npc_name": npc,
                            "item_key": item_key,
                            "count": cnt,
                        })

            # Durum 2: <value><item>...</item></value>
            if not found_inner:
                for inner_item in val_el:
                    if local_tag(inner_item.tag) == "item":
                        found_inner = True
                        item_key = first_value_text(find_child(inner_item, "key"), "")
                        v_txt = first_value_text(find_child(inner_item, "value"), "0")
                        try:
                            cnt = int(float(v_txt))
                        except ValueError:
                            cnt = 0
                        total += cnt
                        gifted_records.append({
                            "npc_name": npc,
                            "item_key": item_key,
                            "count": cnt,
                        })

            # Durum 3: Doğrudan <value><int>58</int></value>
            if not found_inner:
                v_txt = first_value_text(val_el, "0")
                try:
                    total += int(float(v_txt))
                except ValueError:
                    pass

            cumulative_gifts[npc] = cumulative_gifts.get(npc, 0) + total

    # 2) <friendshipData>: puan, kalp, haftalık sayaç ve durum
    fdata_node = find_child(player, "friendshipData")
    if fdata_node is None:
        raise ValueError("XML içinde <friendshipData> düğümü bulunamadı.")

    rows = []
    for item in fdata_node:
        if local_tag(item.tag) != "item":
            continue
        npc = first_value_text(find_child(item, "key"))
        val_el = find_child(item, "value")
        fr = find_child(val_el, "Friendship") if val_el is not None else None
        if not npc or fr is None:
            continue

        points = int(float(child_text(fr, "Points", "0")))
        gifts_this_week = int(float(child_text(fr, "GiftsThisWeek", "0")))
        gifts_today = int(float(child_text(fr, "GiftsToday", "0")))
        talked_today = child_text(fr, "TalkedToToday", "false").lower() == "true"
        status = child_text(fr, "Status", "Friendly")

        lgd = find_child(fr, "LastGiftDate")
        if lgd is not None:
            yr = child_text(lgd, "Year", "")
            sn = child_text(lgd, "Season", "")
            dm = child_text(lgd, "DayOfMonth", "")
            last_gift_date = f"Y{yr}-{sn}-{dm}" if (yr and sn and dm) else None
        else:
            last_gift_date = None

        rows.append({
            "npc_name": npc,
            "friendship_points": points,
            "hearts": points // 250,
            "gift_count": cumulative_gifts.get(npc, 0),
            "gifts_this_week": gifts_this_week,
            "gifts_today": gifts_today,
            "talked_today": talked_today,
            "is_marriageable": npc in MARRIAGEABLE,
            "status": status,
            "last_gift_date": last_gift_date,
        })

    df = (
        pd.DataFrame(rows)
        .sort_values("friendship_points", ascending=False)
        .reset_index(drop=True)
    )
    return df, gifted_records


def merge_quality(df: pd.DataFrame, gifted_records: list[dict], quality_path: Path) -> pd.DataFrame:
    if not quality_path.exists():
        print(f"UYARI: {quality_path} bulunamadı, avg_quality eklenmedi.")
        return df

    qdf = pd.read_csv(quality_path)
    cols_lower = {c.lower().strip(): c for c in qdf.columns}

    def to_score(series: pd.Series) -> pd.Series:
        num = pd.to_numeric(series, errors="coerce")
        if num.isna().all():
            return series.astype(str).str.lower().str.strip().map(TIER_MAP)
        return num

    npc_col = next((cols_lower[k] for k in ["npc_name", "npc", "villager", "character", "name"] if k in cols_lower), None)
    item_col = next((cols_lower[k] for k in ["item_id", "item_name", "item", "gift_item", "gift"] if k in cols_lower), None)
    score_col = next((cols_lower[k] for k in ["avg_quality", "mean_quality", "quality_score", "gift_quality_score", "score", "quality", "tier", "preference"] if k in cols_lower), None)
    count_col = next((cols_lower[k] for k in ["count", "qty", "quantity", "gift_count", "times_given"] if k in cols_lower), None)

    if score_col is None:
        print(f"UYARI: quality.csv içinde skor/kalite sütunu bulunamadı: {list(qdf.columns)}")
        return df

    qdf = qdf.copy()
    qdf["_qscore"] = to_score(qdf[score_col])
    qdf = qdf.dropna(subset=["_qscore"])

    # Durum A: quality.csv NPC bazlı veya NPC + eşya bazlı
    if npc_col is not None:
        qdf["_npc"] = qdf[npc_col].astype(str).str.strip()
        if count_col is not None and pd.to_numeric(qdf[count_col], errors="coerce").notna().any():
            qdf["_w"] = pd.to_numeric(qdf[count_col], errors="coerce").fillna(0.0).clip(lower=0.0)
            qdf["_ws"] = qdf["_qscore"] * qdf["_w"]
            grp = qdf.groupby("_npc", as_index=False)[["_ws", "_w"]].sum()
            grp["avg_quality"] = np.where(grp["_w"] > 0, grp["_ws"] / grp["_w"], np.nan)
            agg = grp[["_npc", "avg_quality"]].rename(columns={"_npc": "npc_name"})
        else:
            agg = (
                qdf.groupby("_npc", as_index=False)["_qscore"]
                .mean()
                .rename(columns={"_npc": "npc_name", "_qscore": "avg_quality"})
            )
    # Durum B: quality.csv yalnızca eşya bazlı (XML <giftedItems> kayıtlarıyla birleştir)
    elif item_col is not None and gifted_records:
        rdf = pd.DataFrame(gifted_records)
        rdf["_item_norm"] = rdf["item_key"].astype(str).str.strip().str.replace(r"^\([A-Z]+\)", "", regex=True)
        qdf["_item_norm"] = qdf[item_col].astype(str).str.strip().str.replace(r"^\([A-Z]+\)", "", regex=True)
        joined = rdf.merge(
            qdf[["_item_norm", "_qscore"]].drop_duplicates("_item_norm"),
            on="_item_norm",
            how="inner",
        )
        joined["_ws"] = joined["_qscore"] * joined["count"]
        grp = joined.groupby("npc_name", as_index=False)[["_ws", "count"]].sum()
        grp["avg_quality"] = np.where(grp["count"] > 0, grp["_ws"] / grp["count"], np.nan)
        agg = grp[["npc_name", "avg_quality"]]
    else:
        print(f"UYARI: quality.csv sütunları otomatik eşleşmedi: {list(qdf.columns)}")
        return df

    merged = df.merge(agg, on="npc_name", how="left")
    matched = int(merged["avg_quality"].notna().sum())
    print(f"quality.csv birleştirildi: {matched}/{len(merged)} NPC eşleşti. (quality sütunları: {list(qdf.columns[:-1])})")
    return merged


def main() -> None:
    root = find_project_root()
    xml_path = root / "data" / "raw" / "stardew_save_data.xml"
    quality_path = root / "data" / "processed" / "quality.csv"
    out_path = root / "data" / "processed" / "npc_features.csv"

    df, gifted_records = parse_save_xml(xml_path)
    df = merge_quality(df, gifted_records, quality_path)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)

    print(f"\nKaydedildi: {out_path} | şekil: {df.shape}")
    cols_to_show = [c for c in ["npc_name", "friendship_points", "hearts", "gift_count", "gifts_this_week", "avg_quality"] if c in df.columns]
    print(df[cols_to_show].head(10).to_string(index=False))

    assert df["gift_count"].max() > 2, (
        "HATA: gift_count max <= 2 geldi! XML'deki <giftedItems> yapısı farklı olabilir."
    )
    print("\nKontrol OK: gift_count artık kümülatif toplam hediye sayısını içeriyor.")


if __name__ == "__main__":
    main()