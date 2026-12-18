# Spec 17: Series tập luyện, mỗi tập là một video ghép nhiều bài
**Quyết định:** Thử nhỏ với một tập miễn phí trước.   **Ngày:** 2026-12-18. Đề xuất, chờ founder duyệt.
Ba vai cùng làm: `workout-video-researcher` (dạng video), `sport-conditioning-coach` (bài và liều), `sport-product-owner` (xếp việc). Thay cho lát 3 của `docs/launch/training-content-review-2026-12-18.md`; spec 15 (động lực) nhập vào đây.

**Một câu:** bấm một lần, tập theo một video dọc liền mạch khoảng 10 phút đi qua năm động tác theo đúng thứ tự (làm nóng, nhanh, mạnh, thả lỏng); mười hai tập như vậy xếp thành series bốn tuần "Chân vững".

## 1. Xu hướng mang về, và dùng vào đâu
| Điều đang hiệu quả | Loại nguồn | Dùng vào |
|---|---|---|
| Bài không dụng cụ cho người ít thời gian chiếm phần lớn nội dung tập đang lên | Bên bán công cụ | Bìa tập ghi to "10 phút · không dụng cụ" |
| Quãng tập dưới 5 phút dễ theo, có lợi cho tim phổi, không đủ cho sức mạnh chân | Nghiên cứu | Thêm một "tập nhanh 3 phút" cho ngày bận, không hứa khoẻ chân |
| Video ngắn thua ở vài giây đầu | Bên bán công cụ | Bấm là thấy người chuyển động trong 3 giây |
| Đồng hồ của động tác + thanh tiến độ cả buổi + xem trước bài kế lúc nghỉ | Cách các app làm, lời người dùng | Mục 3 |
| Giọng "tập để chơi lâu dài" đang hơn giọng "đốt mỡ" | Bên bán công cụ | Tên series và câu chữ |

Không áp dụng: huấn luyện viên nói trước máy quay, thử thách chạy theo nhạc đang nổi (bản quyền), chữ và nhãn dán phủ lên người mẫu. Chưa tìm được: dạng video ngắn nào hiệu quả riêng cho cầu lông, và tỉ lệ tập xong theo độ dài buổi. Nguồn: `.claude/skills/workout-video-researcher/references/short-workout-video-trends.md`.

## 2. Một tập gồm gì (chuyên gia thể lực)
Tập mẫu **"Chân vững · Tập 1"**, cấp Chuẩn, khoảng 10 phút, dùng năm clip đang có:

| Chặng | Động tác | Liều | Dài |
|---|---|---|---|
| Làm nóng | Trượt ngang thấp, biên độ nhỏ | 1 × 30 giây | 0:40 |
| Làm nóng | Tấn chùng nông, mỗi chân | 2 × 15 giây | 0:40 |
| Làm nóng | Bật cóc thấp | 1 × 10 giây | 0:20 |
| Nhanh | Bật cóc tách bước | 3 × 10 giây, nghỉ 20 | 1:30 |
| Nhanh | Bật ngang giữ vững | 2 × 20 giây, nghỉ 30 | 1:40 |
| Mạnh | Tấn chùng nhón gót, xen kẽ hai chân | 4 × 30 giây, 15 giây đổi chân | 3:00 |
| Mạnh | Ngồi tựa tường nhón gót | 1 × 30 giây, nghỉ 30 | 1:00 |
| Thả lỏng | Trượt ngang thấp, chậm | 2 × 30 giây, nghỉ 15 | 1:30 |

Tổng khoảng 10:20. Thứ tự cố định: bài nhanh khi còn tươi, bài mạnh sau, không bật nhảy khi đã mỏi. Làm nóng bằng chính các động tác ở biên độ nhỏ là thông lệ nghề, nên chưa cần clip mới.

**Series "Chân vững 4 tuần":** 3 tập mỗi tuần, cách ngày. Tập A nghiêng về nhanh (bật cóc, bật ngang), tập B nghiêng về mạnh (tấn chùng, tựa tường), tập C tổng hợp (vòng 6 góc). Tuần 1 cấp Làm quen, tuần 2 và 3 cấp Chuẩn rồi tăng một thứ, tuần 4 nhẹ lại. Nhắc "không tập A hôm trước ngày đánh". Con số từng tuần chuyên gia viết khi lát 2 được duyệt. Tất cả là đề xuất từ tài liệu, chưa có huấn luyện viên thật xem.

## 3. Video trông thế nào (theo giây)
Nguyên tắc: một video dọc chạy liền, người tập không phải chạm màn hình; vùng chân người mẫu luôn trống.

| Lúc | Thấy | Nghe |
|---|---|---|
| Bìa tập (danh sách) | Đoạn ghép năm động tác, mỗi cái nửa giây; "Tập 1 · 10 phút · không dụng cụ" | Không |
| 0:00 bấm Bắt đầu | Người mẫu đã chuyển động; số 3-2-1 đè lên | Nhạc vào, "Three, two, one, go" |
| Suốt buổi, trên cùng | **Thanh tiến độ chia đoạn**, mỗi đoạn là một chặng (như thanh story), đoạn đang tập chạy dần | |
| Trong một hiệp | Vòng đếm giây của động tác (đã có), tên động tác, "2/4" | Nhạc đầy |
| Nghỉ giữa hai hiệp cùng bài | Thẻ nghỉ (đã có); với tấn chùng: "Đổi chân" và hình đã lật | Nhạc dịu, chuông |
| Nghỉ khi **đổi sang bài khác** | Clip bài kế chạy sẵn phía sau, tên bài kế to, một dòng mẹo ("Tiếp đất êm, gối thẳng hàng") | Tiếng "vút" |
| Đổi chặng (nóng → nhanh → mạnh → thả lỏng) | Tên chặng hiện 2 giây giữa màn hình | Nhạc đổi nấc |
| Hết | Các đoạn đầy lần lượt; "5 động tác · 10 phút"; nút "Tập 2" và ngày nên tập | "Done" (đã có) |

Giữ một lớp video và đổi nguồn clip lúc nghỉ, khi hình đang mờ, để không giật (theo CLAUDE.md mục 1). Giảm chuyển động: bỏ đoạn ghép ở bìa, đổi bài bằng mờ dần. Tắt âm: mọi thứ vẫn hiện bằng chữ và rung.

## 4. Màn hình series
Một thẻ lớn ở đầu tab Tập luyện: "Chân vững · 4 tuần · 12 tập", bên dưới là hàng các tập theo tuần, tập đã xong có dấu tích, tập kế tiếp sáng lên với "Tập tiếp". Chỉ đếm cộng dồn ("3/12 tập"), không có chuỗi ngày, không trách khi bỏ. Các bài lẻ hiện có giữ nguyên bên dưới, cho người muốn tập riêng một động tác.

## 5. Làm theo ba lát
| Lát | Người tập nhận được | Cần gì | Chấm thế nào |
|---|---|---|---|
| **1. Một tập** | "Chân vững · Tập 1" chạy liền 10 phút, thanh tiến độ chia đoạn, xem trước bài kế | Không cần clip mới, không cần credit. Trình tập đã biết đi qua nhiều động tác (vòng 6 góc); mở rộng để mỗi bước có liều và clip riêng. Chữ vi/en | Founder tập trọn một lần trên iPhone: có lúc nào phải chạm màn hình, có lúc nào không biết sắp làm gì không |
| **2. Cả series** | 12 tập, màn hình series, lưu tập đã xong trên máy, "Tập tiếp", ba cấp độ | Chuyên gia viết bảng 12 tập. Không cần máy chủ. Thêm sự kiện đo: bắt đầu tập, xong tập, tập thứ hai trong 7 ngày | Sau hai tuần có người dùng: bao nhiêu người xong tập 1, bao nhiêu sang tập 2 |
| **3. Mở rộng** | Tập nhanh 3 phút; thẻ kết quả gửi được; series thứ hai (thân giữa, vai, bắp chân) | Clip mới cho bài mới: cần credit Kling | Chỉ làm khi lát 2 cho thấy có người tập tới tập 3 |

**Miễn phí / Pro (đề xuất):** tuần 1 (3 tập) miễn phí, tuần 2 đến 4 là Pro. Founder quyết khi tới lát 2.

## 6. Founder cần quyết
1. Duyệt làm lát 1 (một tập mẫu, không tốn credit).
