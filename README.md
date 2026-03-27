# Hybrid Multi-Document Vietnamese Summarization System

Hệ thống tóm tắt đa tài liệu tiếng Việt theo phương pháp lai ghép (hybrid), kết hợp extractive và abstractive summarization.

## Cấu trúc Dataset ViMs

- **300 clusters** với 1,945 bài báo (4-10 bài/cluster)
- **Original folder**: Các bài báo gốc được nhóm theo chủ đề
- **S3_summary folder**: 600 file sentence labels (1=quan trọng, 0=không quan trọng)
- **Summary folder**: 600 tóm tắt thủ công (2 annotators/cluster)

## Quy trình xử lý

1. **Data Preprocessing** → `notebooks/1_data_preprocessing.ipynb`
2. **Extractive Summarization** → `notebooks/2_extractive_summarization.ipynb`
3. **Abstractive Summarization** → `notebooks/3_abstractive_summarization.ipynb`
4. **Hybrid Pipeline** → `notebooks/4_hybrid_pipeline.ipynb`
5. **Evaluation** → `notebooks/5_evaluation.ipynb`

## Cài đặt

```bash
cd hybrid-vims-summarization
pip install -r requirements.txt
```

## Chạy notebooks theo thứ tự

```bash
jupyter notebook notebooks/
```

## Tham khảo

```
@article{tran2020vims,
  title={ViMs: a high-quality Vietnamese dataset for abstractive multi-document summarization},
  author={Tran, Nhi-Thao and Nghiem, Minh-Quoc and Nguyen, Nhung TH and Nguyen, Ngan Luu-Thuy and Van Chi, Nam and Dinh, Dien},
  journal={Language Resources and Evaluation},
  volume={54},
  number={4},
  pages={893--920},
  year={2020},
  publisher={Springer}
}
```
