# penempatan-halte-optimal

Penempatan halte optimal dengan Maximum Coverage Location Problem (MCLP): memilih lokasi dari kandidat node jalan untuk memaksimalkan penduduk yang tercakup radius layanan.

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
