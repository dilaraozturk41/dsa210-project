import sys
sys.path.append("../src")  # Ana dizinden çalıştırıyorsan "src" yap
from stardew_common import load_save, TASTE_SCORE
import pandas as pd
from pathlib import Path

# 1. XML kayıt dosyasını yükle
save_path = Path("../data/raw/stardew_save_data.xml")
if not save_path.exists():
    save_path = Path("data/raw/stardew_save_data.xml")

df = load_save(save_path)

# 2. Senin kayıt dosyandaki 87 eşya için Stardew Valley beğenme kuralları
# Universal Loves (+2)
UNI_LOVE = {"74"}  # Prismatic Shard

# Universal Likes (+1) - Genel favoriler ve artisan/yemek/mücevher ürünleri
UNI_LIKE = {
    "66", "70", "72", "80", "82", "84",  # Amethyst, Jade, Diamond, Quartz, Fire Quartz, Frozen Tear
    "216", "223", "224", "229", "233", "234", "244",  # Bread, Cookie, Spaghetti, Tortilla, Ice Cream, Blueberry Tart, Roots Platter
    "194", "195", "196", "198", "207",  # Fried Egg, Omelet, Salad, Baked Fish, Bean Hotpot
    "340", "344", "346", "395", "403", "613"  # Honey, Jelly, Beer, Coffee, Field Snack, Apple
}

# Universal Dislikes (-1) - Ham malzemeler, tohumlar, balıklar, kazı eşyaları
UNI_DISLIKE = {
    "113", "330", "378", "388", "390",  # Chicken Statue, Clay, Copper Ore, Wood, Stone
    "334", "335", "336",  # Copper/Iron/Gold Bar
    "140", "141", "145", "146", "147", "152", "153", "267", "698", "716", "721",  # Balıklar ve yosunlar
    "566", "571", "814",  # Mineraller / fosiller
    "296", "300", "304", "398", "404", "406", "408", "410", "412", "414", "416",  # Meyve/sebze/toplayıcılık (istisnalar aşağıda)
    "174", "176", "182", "186"  # Yumurtalar ve sütler (bazıları Like sayar, istisnalarda)
}

# Universal Hates (-2) - Çöpler ve canavar ganimetleri
UNI_HATE = {"167", "168", "170", "769"}  # Joja Cola, Trash, Broken Glasses, Void Essence

# Karakter bazlı özel Loves (+2), Likes (+1), Dislikes (-1), Hates (-2) istisnaları
NPC_OVERRIDES = {
    "Shane": {"love": {"260", "346", "206"}, "like": {"174", "176", "182", "186", "400", "254", "613", "88", "90", "Powdermelon"}, "dislike": {"395", "80"}},
    "Pam": {"love": {"346", "24", "198", "90"}, "like": {"18", "22", "186", "398", "400", "613", "88", "Powdermelon"}},
    "Willy": {"love": {"72", "698", "82", "336"}, "like": {"80", "334", "335", "140", "141", "145", "146", "147", "267", "716", "721"}},
    "Leah": {"love": {"196", "398", "406", "408", "412", "414", "416", "186"}, "like": {"18", "22", "174", "176", "182", "296", "399", "400", "402", "404", "410", "418", "613", "88", "90", "Powdermelon"}, "dislike": {"216", "223", "233", "167"}},
    "Emily": {"love": {"66", "70", "82", "84"}, "like": {"80", "18", "402", "418", "174", "176", "182", "186", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"233", "198"}},
    "Gus": {"love": {"72", "267"}, "like": {"18", "400", "613", "88", "90", "Powdermelon"}},
    "Clint": {"love": {"66", "70", "82", "336"}, "like": {"334", "335", "80", "84"}},
    "Marnie": {"love": {"72", "244"}, "like": {"174", "176", "182", "186", "80", "400", "613", "88", "90", "Powdermelon"}},
    "Lewis": {"love": {"260", "207", "200"}, "like": {"188", "254", "270", "272", "282", "283", "300", "304", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"80"}},
    "Alex": {"love": {"194", "195"}, "like": {"174", "176", "182", "186", "24", "188", "254", "270", "272", "282", "283", "400", "613", "88", "90", "Powdermelon"}},
    "Penny": {"love": {"72", "254", "244", "404"}, "like": {"22", "186", "400", "613", "88", "90", "Powdermelon"}, "hate": {"346"}},
    "Linus": {"love": {"88", "90", "234"}, "like": {"16", "18", "22", "296", "398", "399", "402", "404", "406", "408", "410", "412", "414", "416", "418", "174", "176", "182", "186", "400", "613", "Powdermelon"}},
    "Robin": {"love": {"186", "224"}, "like": {"400", "613", "88", "90", "Powdermelon", "388", "390", "80"}},
    "Demetrius": {"love": {"233", "207"}, "like": {"174", "176", "182", "186", "400", "613", "88", "90", "Powdermelon", "398"}},
    "Maru": {"love": {"72", "336", "400"}, "like": {"334", "335", "80", "82", "84", "613", "88", "90", "Powdermelon"}},
    "Sebastian": {"love": {"84"}, "like": {"80", "270"}, "dislike": {"174", "176", "182", "186", "340", "400", "613", "88", "90", "Powdermelon"}, "hate": {"195"}},
    "Abigail": {"love": {"66", "223", "282"}, "like": {"80", "82", "84", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"174", "176", "182", "186", "188", "270", "272", "283"}},
    "Sam": {"love": {"90", "167"}, "like": {"174", "176", "182", "186", "400", "613", "88", "Powdermelon"}},
    "Harvey": {"love": {"395", "348", "342"}, "like": {"16", "18", "22", "398", "399", "400", "402", "404", "406", "408", "410", "412", "414", "416", "418", "613", "88", "90", "Powdermelon"}},
    "Elliott": {"love": {"215", "715"}, "like": {"400", "613", "88", "90", "Powdermelon", "393", "397"}},
    "Haley": {"love": {"88", "421"}, "like": {"18", "402", "418", "400", "613", "90", "Powdermelon"}, "dislike": {"16", "22", "296", "399", "404", "406", "408", "410", "412", "414", "416", "80"}},
    "Caroline": {"love": {"213"}, "like": {"18", "402", "418", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"80"}},
    "Pierre": {"love": {"202"}, "like": {"174", "176", "182", "186", "18", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"399", "24", "188", "254", "270", "272", "282", "283"}},
    "Jodi": {"love": {"72", "233"}, "like": {"174", "176", "182", "186", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"18"}},
    "Kent": {"love": {"607", "649"}, "like": {"174", "176", "182", "186", "18", "400", "613", "88", "90", "Powdermelon"}, "hate": {"186", "229"}},
    "George": {"love": {"20"}, "like": {"18", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"398", "404", "406", "408", "410", "412", "414", "416", "80"}},
    "Evelyn": {"love": {"72", "223", "283"}, "like": {"18", "186", "402", "418", "400", "613", "88", "90", "Powdermelon"}, "dislike": {"399", "393", "397"}},
    "Wizard": {"love": {"769"}, "like": {"80", "82", "84", "66", "70", "72", "404"}},
    "Dwarf": {"love": {"66", "70", "82", "84", "60"}, "like": {"80"}},
    "Krobus": {"love": {"72", "769", "24", "16", "304"}, "like": {"80", "82", "84"}},
    "Sandy": {"love": {"18", "402", "418"}, "like": {"88", "90", "400", "613", "Powdermelon", "186"}},
    "Jas": {"love": {"221", "595"}, "like": {"18", "402", "418", "186", "400", "613", "88", "90", "Powdermelon"}},
    "Vincent": {"love": {"398", "221"}, "like": {"18", "402", "418", "186", "400", "613", "88", "90", "Powdermelon"}}
}

def get_taste(npc, item_id):
    ov = NPC_OVERRIDES.get(npc, {})
    for level in ("love", "like", "dislike", "hate"):
        if item_id in ov.get(level, set()):
            return level
    if item_id in UNI_LOVE: return "love"
    if item_id in UNI_HATE: return "hate"
    if item_id in UNI_LIKE: return "like"
    if item_id in UNI_DISLIKE: return "dislike"
    return "neutral"

rows = []
for _, r in df.iterrows():
    if r["gifts"] == 0:
        continue
    total_score = sum(TASTE_SCORE[get_taste(r["npc"], i)] * n for i, n in r["items"].items())
    rows.append({
        "npc": r["npc"],
        "gifts": r["gifts"],
        "points": r["points"],
        "status": r["status"],
        "quality": round(total_score / r["gifts"], 4)
    })

out_df = pd.DataFrame(rows).sort_values("points", ascending=False)
out_dir = Path("../data/processed") if Path("../data").exists() else Path("data/processed")
out_dir.mkdir(parents=True, exist_ok=True)
out_df.to_csv(out_dir / "quality.csv", index=False)

print("Başarıyla oluşturuldu: data/processed/quality.csv")
print(out_df.head(10).to_string(index=False))
