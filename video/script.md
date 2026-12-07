# Kịch bản video (tối đa 5 phút, khoảng 620 từ)

Nói chậm, rõ; mỗi mục khớp nội dung các slide trong `slides/slides.pdf` (8 trang, theo mẫu của lớp: slide 2 tóm tắt, 3 giới thiệu, 4 mục tiêu, 5 và 6 phương pháp, 7 kết quả dự kiến). Thời gian là gợi ý; thu thử một lần để chắc không vượt 5 phút.

**0:00 – Slide 1 (20 giây)**
Xin chào thầy và các bạn. Em là Nguyễn Lưu Minh Đăng, lớp CS2205. Đề tài của em là tìm kiếm lai và gắn thẻ tự động cho truy vấn tiếng Việt trên kho ảnh số, với trọng tâm là ngưỡng tin cậy và khối lượng duyệt của con người.

**0:20 – Slide 2 và 3: Bối cảnh (40 giây)**
Trong hệ thống quản lý tài sản số, ảnh chỉ tìm được khi có thẻ và metadata đầy đủ. Gắn thẻ thủ công rất tốn công nên nhiều hệ thống dùng gắn thẻ tự động và tìm kiếm bằng embedding ảnh-văn bản. Có hai vấn đề. Thứ nhất, các mô hình này chủ yếu được đánh giá bằng truy vấn tiếng Anh, trong khi người Việt gõ truy vấn ngắn, có dấu hoặc không dấu. Thứ hai, thẻ tự động luôn có sai sót, nên ngưỡng tin cậy quyết định số thẻ sai lọt qua và số thẻ phải duyệt.

**1:00 – Slide 3: Công trình liên quan (40 giây)**
CLIP và SigLIP 2 cho phép tìm ảnh bằng câu mô tả, nhưng SigLIP 2 vẫn huấn luyện với khoảng 90% dữ liệu tiếng Anh. Với tiếng Việt, ViCLIP-OT đánh giá trên truy vấn dạng chú thích dài. Về xếp hạng có RRF và tổ hợp tuyến tính; về độ tin cậy có temperature scaling và khung chọn lọc. Trong phạm vi em tìm kiếm, chưa thấy công trình đã xác nhận nào kết hợp thẻ với embedding cho truy vấn tiếng Việt, kèm đánh giá ngưỡng theo khối lượng duyệt. Đây là kết luận từ một lượt tìm kiếm có giới hạn.

**1:40 – Slide 4: Câu hỏi và mục tiêu (30 giây)**
Ba câu hỏi: cấu hình nào tốt nhất cho truy vấn tiếng Việt; bỏ dấu và đổi ngôn ngữ ảnh hưởng bao nhiêu; ngưỡng tin cậy và hiệu chuẩn ảnh hưởng thế nào đến độ chính xác của thẻ và khối lượng duyệt. Tương ứng là ba mục tiêu: xây bộ đánh giá, so sánh cấu hình, đo ngưỡng.

**2:10 – Slide 5: Dữ liệu (35 giây)**
Khoảng 5.000 ảnh từ Open Images hoặc Wikimedia Commons, giấy phép và tác giả lưu theo từng ảnh, repo chỉ công bố mã ảnh và chú thích mới tạo. Khoảng 100 truy vấn tiếng Việt do em viết, mỗi truy vấn có bản có dấu, không dấu và tiếng Anh song song. Nhãn thu bằng pooling rồi chấm tay; hai người chấm độc lập trên 20 truy vấn để tính Cohen's kappa. Tập kiểm thử chỉ dùng một lần.

**2:45 – Slide 5: Bốn cấu hình (35 giây)**
S1 là BM25 trên thẻ. S2 là embedding đa ngữ. S3 là dịch truy vấn sang tiếng Anh rồi tìm. S4 là lai S1 và S2 bằng RRF hoặc tổ hợp tuyến tính. Độ đo gồm nDCG@10, Recall@k, MRR và độ trễ, so sánh ghép cặp theo truy vấn.

**3:20 – Slide 6: Gắn thẻ và duyệt (35 giây)**
Mô hình gắn thẻ zero-shot theo khoảng 200 thẻ song ngữ, mỗi thẻ có điểm tin cậy. Điểm từ ngưỡng tau trở lên được tự áp dụng, phần còn lại vào hàng đợi duyệt. Em hiệu chuẩn bằng temperature scaling rồi vẽ đường cong độ chính xác theo độ phủ, và đo khối lượng duyệt ở từng ngưỡng.

**3:55 – Slide 7: Kết quả mong đợi (30 giây)**
Đây là đề cương nên chưa có kết quả. Sản phẩm mong đợi là bộ truy vấn có nhãn, bảng so sánh bốn cấu hình, đường cong đánh đổi giữa ngưỡng và khối lượng duyệt, và khuyến nghị cấu hình. Em đặt ba giả thuyết để kiểm chứng; nếu bị bác bỏ, kết quả vẫn cho biết nên dùng nhánh nào.

**4:25 – Slide 6 và 7: Rủi ro (25 giây)**
Thí nghiệm chủ yếu là suy luận trên một GPU 8 GB. Nếu thiếu thời gian, em giữ hai câu hỏi đầu làm lõi. Hạn chế gồm cỡ mẫu nhỏ, nhiễu dịch máy và nhãn chủ yếu do một người chấm.

**4:50 – Kết (10 giây)**
Em xin cảm ơn thầy và các bạn đã lắng nghe.

---
Ghi chú khi thu: slide 8 (tài liệu tham khảo) chỉ hiện lướt, không cần đọc. Khi ghi âm, đọc "tau" cho ký hiệu ngưỡng.

