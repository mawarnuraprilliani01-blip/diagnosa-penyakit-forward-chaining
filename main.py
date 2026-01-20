# main.py
# Sistem Pakar Diagnosa Penyakit Ringan (Forward Chaining)
# Referensi: WHO, CDC, NHS, Kemenkes RI
# Jalankan: python main.py

from typing import Dict, List, Set, Tuple


def ask_yes_no(question: str) -> bool:
    while True:
        ans = input(f"{question} (y/n): ").strip().lower()
        if ans in ("y", "ya", "yes"):
            return True
        if ans in ("n", "no", "tidak", "t"):
            return False
        print("Input tidak valid. Ketik y atau n.")


def forward_chaining(facts: Set[str], rules: List[Dict]) -> Tuple[Set[str], List[str]]:
    fired = []
    changed = True

    while changed:
        changed = False
        for rule in rules:
            conditions = set(rule["if_all"])
            conclusion = rule["then"]

            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                fired.append(rule["name"])
                changed = True

    return facts, fired


def generate_suggestions(facts: Set[str], diagnoses: List[str]) -> List[str]:
    suggestions = []

    # ===== Saran berbasis gejala =====
    if "pilek" in facts:
        suggestions.append("Gunakan pakaian hangat dan hindari udara dingin.")

    if "batuk" in facts:
        suggestions.append("Perbanyak minum air putih hangat dan hindari asap rokok.")

    if "sakit_tenggorokan" in facts:
        suggestions.append("Hindari minuman dingin dan bisa berkumur dengan air hangat.")

    if "demam" in facts:
        suggestions.append("Istirahat cukup dan lakukan kompres hangat bila perlu.")

    if "nyeri_otot" in facts:
        suggestions.append("Lakukan peregangan ringan dan istirahat yang cukup.")

    if "lemas" in facts:
        suggestions.append("Kurangi aktivitas berat dan perbanyak waktu istirahat.")

    if "mual" in facts or "nyeri_perut" in facts:
        suggestions.append("Makan dengan porsi kecil tapi sering dan hindari makanan pedas.")

    if "diare" in facts:
        suggestions.append("Perbanyak cairan dan konsumsi oralit untuk mencegah dehidrasi.")

    # ===== Saran berbasis diagnosa =====
    for d in diagnoses:
        if "Flu" in d:
            suggestions.append("Gunakan masker dan hindari kontak dekat dengan orang lain.")

        if "ISPA" in d:
            suggestions.append("Jaga kebersihan tangan dan terapkan etika batuk.")

        if "Maag" in d or "Gastritis" in d:
            suggestions.append("Hindari kopi, soda, dan makanan asam.")

        if "Diare" in d:
            suggestions.append("Istirahat dan hindari makanan berminyak sementara.")

    # ===== Saran umum (selalu ada) =====
    suggestions.append("Jika gejala memburuk atau tidak membaik dalam 2–3 hari, periksa ke dokter.")
    suggestions.append("Jika muncul sesak napas, nyeri dada, atau demam tinggi → segera ke IGD.")

    return suggestions


def main():
    print("=" * 65)
    print("SISTEM PAKAR DIAGNOSA PENYAKIT RINGAN")
    print("Metode: Forward Chaining")
    print("=" * 65)

    # ===============================
    # 1. Gejala
    # ===============================
    symptoms: Dict[str, str] = {
        "demam": "Apakah Anda mengalami demam",
        "batuk": "Apakah Anda batuk",
        "pilek": "Apakah Anda pilek atau hidung tersumbat",
        "sakit_tenggorokan": "Apakah Anda sakit tenggorokan",
        "bersin": "Apakah Anda sering bersin",
        "sakit_kepala": "Apakah Anda sakit kepala",
        "nyeri_otot": "Apakah Anda nyeri otot atau pegal",
        "lemas": "Apakah Anda merasa lemas",
        "mual": "Apakah Anda mual",
        "muntah": "Apakah Anda muntah",
        "diare": "Apakah Anda diare",
        "nyeri_perut": "Apakah Anda nyeri atau perih di perut",
    }

    # ===============================
    # 2. Rules (UMUM → SPESIFIK)
    # ===============================
    rules: List[Dict] = [

        # LEVEL 1
        {"name": "R1", "if_all": ["batuk"], "then": "PENYAKIT:Gangguan Saluran Pernapasan Ringan"},
        {"name": "R2", "if_all": ["demam"], "then": "PENYAKIT:Infeksi Ringan"},
        {"name": "R3", "if_all": ["lemas"], "then": "PENYAKIT:Kelelahan atau Penurunan Kondisi Tubuh"},
        {"name": "R4", "if_all": ["mual"], "then": "PENYAKIT:Gangguan Pencernaan Ringan"},

        # LEVEL 2
        {"name": "R5", "if_all": ["pilek", "bersin"], "then": "PENYAKIT:Pilek (Common Cold)"},
        {"name": "R6", "if_all": ["sakit_tenggorokan", "batuk"], "then": "PENYAKIT:Radang Tenggorokan Ringan"},
        {"name": "R7", "if_all": ["mual", "nyeri_perut"], "then": "PENYAKIT:Gastritis / Maag Ringan"},
        {"name": "R8", "if_all": ["diare", "mual"], "then": "PENYAKIT:Diare Akut Ringan"},

        # LEVEL 3
        {"name": "R9", "if_all": ["demam", "batuk", "pilek"], "then": "PENYAKIT:ISPA Ringan"},
        {"name": "R10", "if_all": ["demam", "batuk", "pilek", "lemas"], "then": "PENYAKIT:Flu Ringan (Influenza)"},
        {"name": "R11", "if_all": ["demam", "nyeri_otot", "sakit_kepala"], "then": "PENYAKIT:Flu dengan Nyeri Otot"},
    ]

    # ===============================
    # 3. Input user
    # ===============================
    facts: Set[str] = set()
    print("\nJawab pertanyaan berikut:\n")

    for sym, q in symptoms.items():
        if ask_yes_no(q):
            facts.add(sym)

    # ===============================
    # 4. Inferensi
    # ===============================
    final_facts, fired_rules = forward_chaining(facts, rules)
    diagnoses = [f for f in final_facts if f.startswith("PENYAKIT:")]

    # ===============================
    # 5. Output
    # ===============================
    print("\n" + "-" * 65)
    print("HASIL DIAGNOSA")
    print("-" * 65)

    for d in sorted(diagnoses):
        print(f"- {d.split(':', 1)[1]}")

    print("\nRule yang aktif:", ", ".join(fired_rules))

    print("\nSaran:")
    for s in generate_suggestions(facts, diagnoses):
        print(f"- {s}")

    print("-" * 65)
    print("Catatan: Sistem ini hanya untuk edukasi, bukan pengganti diagnosis dokter.")
    print("-" * 65)


if __name__ == "__main__":
    main()
