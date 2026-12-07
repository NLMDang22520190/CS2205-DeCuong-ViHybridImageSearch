# Tìm kiếm lai và gắn thẻ tự động cho truy vấn tiếng Việt trên kho ảnh số

Đồ án cuối kỳ CS2205 – Phương pháp nghiên cứu khoa học (UIT). Đây là **đề cương nghiên cứu**: repo chưa có kết quả thực nghiệm.

**English title:** Hybrid search and automatic tagging for Vietnamese queries over digital image collections: evaluating confidence thresholds and human review workload.

## Nội dung

| Thư mục | Nội dung |
|---|---|
| [docs/decuong.pdf](docs/decuong.pdf) | Đề cương (tóm tắt, giới thiệu, mục tiêu, nội dung và phương pháp, kết quả mong đợi, tài liệu tham khảo) |
| [slides/slides.pdf](slides/slides.pdf) | Slide trình bày (8 trang); [slides.pptx](slides/slides.pptx) là bản chỉnh sửa được |
| [slides/poster.pdf](slides/poster.pdf) | Poster |
| [video/script.md](video/script.md) | Kịch bản video 5 phút |
| [survey/research_survey.md](survey/research_survey.md) | Khảo sát tài liệu, có nhãn VERIFIED / INFERRED / UNVERIFIED cho từng nguồn |
| [figures/](figures) | Hình sơ đồ (SVG, PNG) dùng trong slide và poster; `make_figs.py` sinh lại |
| [docs/photo_credits.md](docs/photo_credits.md) | Tác giả và giấy phép của ảnh dùng trong slide, poster |
| [eval/](eval) | Bộ khung đánh giá: nDCG@10, Recall@k, MRR, RRF, đường cong độ chính xác theo độ phủ, kèm test |
| [data/](data) | Mẫu tệp truy vấn và bản ghi giấy phép ảnh (chưa có dữ liệu thật) |

## Câu hỏi nghiên cứu

1. Với truy vấn tiếng Việt, cấu hình nào (từ khóa, embedding đa ngữ, dịch rồi tìm, lai) cho kết quả tốt nhất?
2. Bỏ dấu và đổi ngôn ngữ truy vấn làm chất lượng thay đổi bao nhiêu?
3. Ngưỡng tin cậy của thẻ tự động quyết định độ chính xác của thẻ và khối lượng duyệt như thế nào, và hiệu chuẩn có thay đổi điều đó không?

## Chạy thử bộ khung đánh giá

```
cd eval
python -m unittest -v
```

Chỉ cần Python 3, không cần thư viện ngoài.

## Dữ liệu và giấy phép

Repo không chứa ảnh. Dự kiến chỉ công bố mã ảnh, đường dẫn và chú thích mới tạo; giấy phép và tác giả của từng ảnh được ghi trong [data/image_licenses_template.csv](data/image_licenses_template.csv). Giấy phép của từng bộ dữ liệu cần kiểm tra lại trước khi dùng (xem khảo sát).

## Tác giả

Nguyễn Lưu Minh Đăng (MSSV 26848028) – CS2205.AUG2026, UIT.

