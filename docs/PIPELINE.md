# Quy trình làm một bài tập có video (bắt buộc từ 2026-12-18)

Founder yêu cầu sau khi thấy clip bật ngang sai động tác. Thứ tự dưới đây không được đảo và không bước nào được bỏ. **Clip nào chưa có phiếu duyệt của chuyên gia thì không vào app.**

## Vì sao trước đây sai
Xem lại từng khung hình của cả năm clip (18/12), không clip nào khớp hoàn toàn với bài nó minh hoạ:

| Clip | Bài ghi là | Clip thật sự cho thấy | Kết luận |
|---|---|---|---|
| Skater Jump | Bật sang ngang, đáp **một chân**, giữ vững 2 giây | Chạy bật chéo ra khỏi thảm, tay dang, đáp xong chân kia chạm đất ngay, không lần nào giữ | **Sai, làm lại** |
| Pogo Jump | Nhún nhanh trên mũi chân, hai chân ngang vai | Bật chậm từ thế chân trước chân sau, khoảng 2 lần trong 5 giây | **Sai, làm lại** |
| Wall Sit | Wall Sit, **nhón gót** | Wall Sit đúng, nhưng có vẻ nhấc **mũi chân** chứ không nhón gót; tay tì lên đùi | **Sai chi tiết chính, làm lại** |
| Lunge Hold | **Giữ yên** ở 90°, nhón gót chân trước | Lên xuống liên tục, gót chân trước không rời sàn | Động tác đẹp nhưng **không phải bài ghi trên thẻ** |
| Cossack Squat | Trượt thấp, sâu hai bên | Đúng hướng, nhưng nông | Tạm được cho cấp Làm quen |

Nguyên nhân, theo thứ tự nặng nhẹ:
1. **Làm ngược.** Clip được tạo trước, từ tên bài, rồi mới viết liều lượng và chữ quanh nó. Không có bản mô tả động tác nào để máy tạo video bám theo, nên máy tự bịa.
2. **Không ai có chuyên môn duyệt clip.** Các lần kiểm tra chỉ xem khung hình có cắt đầu, có giật ở chỗ nối không; bài kiểm tra tự động không nhìn thấy động tác.
3. **Mọi clip bị ép vào 5 giây.** Một lần bật rồi giữ 2 giây mỗi bên không vừa trong 5 giây.
4. **Sáng nay chuyên gia thể lực (vai do tôi dựng) duyệt liều lượng mà không mở clip ra xem.** Bảng liều vì thế đặt cho động tác trên giấy, không phải động tác trong clip. Đây là lỗi của tôi.

## Bảy bước, mỗi bước một cửa
| # | Ai | Làm ra | Cửa duyệt (ai ký, kiểm gì) |
|---|---|---|---|
| 1 | **Chuyên gia thể lực** (`sport-conditioning-coach`) | **Phiếu bài tập**: mục đích, tư thế đầu và cuối, nhịp từng lần, 3 đến 5 điểm phải thấy, lỗi không được có, bên nào, liều theo ba cấp, bản dễ hơn, khi nào dừng | Huấn luyện viên duyệt lại như một lượt độc lập, đối chiếu từng mục với tài liệu chuyên môn và ghi nguồn (founder giao quyền này ngày 18/12: "cho hlv duyệt đi"). Trước khi phát hành rộng: một huấn luyện viên thật xem các phiếu |
| 2 | **Người làm nội dung** (`workout-content-developer`, dùng số liệu của `workout-video-researcher`) | **Kịch bản clip**: từng giây thấy gì, góc máy nào để thấy được các điểm của phiếu, clip dài bao nhiêu cho khớp nhịp, cảnh cận, chữ dẫn, nhạc, rung | Chuyên gia ký: kịch bản không làm sai hay che mất động tác |
| 3 | **Thiết kế** (`senior-product-designer`) | **Ảnh tư thế chính** (đầu, giữa, cuối) và bố cục màn hình quanh chúng | Chuyên gia chấm từng ảnh theo các điểm của phiếu. Ảnh rẻ hơn video nhiều, nên sai phải bị bắt ở đây |
| 4 | **Tạo video AI** (Kling) | Clip dựng từ các ảnh đã duyệt, tốc độ thật | Chuyên gia chấm **từng khung hình** (cắt 12 khung như bảng trên): mỗi điểm của phiếu đạt hay không. Một điểm không đạt là làm lại, không có "gần đúng" |
| 5 | **Ghép** | Clip + nhạc + giọng + tín hiệu theo kịch bản | Người làm nội dung chấm sáu phép thử (coi được, tập theo được) |
| 6 | **Dev** | Code chỉ từ gói đã duyệt; liều lượng trong code lấy từ phiếu, có bài kiểm tra so khớp | Kiểm thử trên máy ảo; chuyên gia xem lại khung hình **trong app** (cắt, lật hình có thể làm hỏng) |
| 7 | **Founder** | Tập thử trên iPhone | Đạt thì mới phát hành |

Hồ sơ mỗi bài nằm ở `docs/training/drills/<mã bài>/`: `card.md` (bước 1), `script.md` (bước 2), `review.md` (kết quả chấm ở bước 3, 4, 6, kèm ảnh khung hình). Thiếu `review.md` có chữ "đạt" ở bước 4 thì dev không nhận clip.

## Hiện trạng và việc tiếp
- Năm clip hiện có: không clip nào qua được bước 4. Chưa bản nào tới người dùng ngoài nhóm nội bộ.
- Việc làm đẹp trình tập (cắt cảnh, chữ dẫn theo clip) tạm dừng tới khi bài thử có clip đúng; phần nhạc và rung vẫn làm vì không phụ thuộc clip.
- Chạy thử trọn quy trình trên một bài (Lunge Hold). Bước 1 và 2 không tốn gì. Bước 3 và 4 cần credit Kling: ước 100 đến 150 mỗi bài (ba ảnh tư thế, một hoặc hai lần dựng video), hiện còn 11.
