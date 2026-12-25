# penempatan-halte-optimal

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Penempatan halte optimal dengan Maximum Coverage Location Problem (MCLP): memilih lokasi dari kandidat node jalan untuk memaksimalkan penduduk yang tercakup radius layanan.

![Preview penempatan-halte-optimal](assets/preview.png)

## Struktur Proyek

```
penempatan-halte-optimal/
├── .gitignore
├── requirements.txt
├── data/
│   ├── population_grid.geojson
│   ├── street_nodes.csv
├── src/
│   ├── coverage_eval.py
│   ├── map_export.py
│   ├── mclp_model.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/coverage_eval.py
python src/map_export.py
```

Peta halte tersimpan di `halte_optimal.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
