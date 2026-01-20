# diseases_info.py
# Basis informasi penyakit ringan
# Referensi: WHO, CDC, NHS, Kemenkes RI

DISEASES_INFO = {
    "Gangguan Saluran Pernapasan Ringan": {
        "deskripsi": "Gangguan ringan pada saluran pernapasan yang umumnya disebabkan oleh infeksi virus atau iritasi.",
        "gejala": ["batuk", "bersin", "pilek"],
        "referensi": "CDC, NHS",
    },

    "Infeksi Ringan": {
        "deskripsi": "Infeksi ringan yang biasanya ditandai dengan demam dan kondisi tubuh menurun.",
        "gejala": ["demam", "lemas"],
        "referensi": "WHO, Kemenkes RI",
    },

    "Kelelahan atau Penurunan Kondisi Tubuh": {
        "deskripsi": "Kondisi tubuh yang lelah akibat kurang istirahat, stres, atau aktivitas berlebihan.",
        "gejala": ["lemas", "sakit_kepala"],
        "referensi": "Kemenkes RI",
    },

    "Pilek (Common Cold)": {
        "deskripsi": "Infeksi virus ringan pada hidung dan tenggorokan.",
        "gejala": ["pilek", "bersin", "sakit_tenggorokan"],
        "referensi": "CDC, NHS",
    },

    "Radang Tenggorokan Ringan": {
        "deskripsi": "Peradangan pada tenggorokan yang biasanya disebabkan oleh infeksi virus.",
        "gejala": ["sakit_tenggorokan", "batuk"],
        "referensi": "NHS",
    },

    "ISPA Ringan": {
        "deskripsi": "Infeksi Saluran Pernapasan Akut ringan yang menyerang hidung dan tenggorokan.",
        "gejala": ["demam", "batuk", "pilek"],
        "referensi": "Kemenkes RI, WHO",
    },

    "Flu Ringan (Influenza)": {
        "deskripsi": "Penyakit akibat virus influenza dengan gejala ringan hingga sedang.",
        "gejala": ["demam", "batuk", "pilek", "lemas"],
        "referensi": "CDC, WHO",
    },

    "Flu dengan Nyeri Otot": {
        "deskripsi": "Flu yang disertai nyeri otot dan sakit kepala.",
        "gejala": ["demam", "nyeri_otot", "sakit_kepala"],
        "referensi": "CDC",
    },

    "Gastritis / Maag Ringan": {
        "deskripsi": "Peradangan lambung ringan akibat pola makan tidak teratur atau iritasi.",
        "gejala": ["mual", "nyeri_perut"],
        "referensi": "WHO, Kemenkes RI",
    },

    "Diare Akut Ringan": {
        "deskripsi": "Diare ringan yang biasanya disebabkan oleh infeksi atau makanan.",
        "gejala": ["diare", "mual"],
        "referensi": "WHO",
    },
}
