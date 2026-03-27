# ✅ PATHS ĐÃ ĐƯỢC SỬA - CHUẨN BỊ SẴN SÀNG

## Vị trí ViMs Dataset

**ViMs dataset:** `d:\2. do-an\hybrid-vims-summarization\data\raw\ViMs\`

Cấu trúc:
```
d:\2. do-an\hybrid-vims-summarization\data\raw\ViMs\
├── original/      ✓ 300 clusters, 1,945 documents  
├── S3_summary/    ✓ 600 sentence labels (1=important, 0=not)
└── summary/       ✓ 600 reference summaries
```

## Tất cả notebooks đã được cập nhật

| Notebook | Input | Output | Status |
|----------|-------|--------|--------|
| `1_data_preprocessing.ipynb` | `data/raw/ViMs/original` | `data/preprocessed` | ✅ Fixed |
| `2_extractive_summarization.ipynb` | `data/preprocessed`, `data/raw/ViMs/S3_summary` | `data/extractive` | ✅ Fixed |
| `3_abstractive_summarization.ipynb` | `data/extractive`, `data/raw/ViMs/summary` | `data/final`, `models/trained` | ✅ Fixed |
| `4_hybrid_pipeline.ipynb` | `data/raw/ViMs/original`, `models/trained/final` | `outputs/summaries` | ✅ Fixed |
| `5_evaluation.ipynb` | `data/raw/ViMs/summary`, `outputs/summaries` | `outputs/evaluation` | ✅ Fixed |

## Chạy notebooks

Bây giờ bạn có thể mở Jupyter và chạy từng notebook theo thứ tự:

```bash
cd d:\2. do-an\hybrid-vims-summarization
jupyter notebook
```

Thứ tự chạy:
1. `1_data_preprocessing.ipynb` - Tiền xử lý dữ liệu
2. `2_extractive_summarization.ipynb` - Trích chọn câu với PhoBERT
3. `3_abstractive_summarization.ipynb` - Sinh tóm tắt với mT5  
4. `4_hybrid_pipeline.ipynb` - Pipeline end-to-end
5. `5_evaluation.ipynb` - Đánh giá ROUGE/BLEU

Tất cả paths giờ đã đúng và sẽ hoạt động!
