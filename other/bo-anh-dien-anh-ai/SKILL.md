---
name: bo-anh-dien-anh-ai
description: Làm nhiều bộ ảnh chân dung điện ảnh bằng AI mà vẫn giữ nguyên 1 khuôn mặt, từ 1 tấm ảnh của người dùng. Có sẵn 5 bộ x 8 cảnh (đô thị đêm, thời xưa, sử thi, lãng mạn, tổng tài), tự vẽ hàng loạt qua Muse hoặc in prompt để dán vào công cụ tạo ảnh khác. Dùng khi người dùng nói "làm bộ ảnh điện ảnh từ mặt tôi", "ảnh trend điện ảnh", "ảnh chân dung AI giữ mặt", "nhiều bản để chọn", "ảnh kiểu tổng tài", hoặc gửi 1 ảnh mẫu trend và muốn có bản của mình.
---

# Bộ ảnh điện ảnh giữ 1 khuôn mặt

Ý chính: **chốt khuôn mặt trước, làm hàng loạt sau.** Vẽ 40 tấm rồi mới phát hiện mặt chưa ưng là phí cả 40 tấm.

`<SKILL>` là thư mục chứa file này. Làm việc trong thư mục riêng của người dùng, không ghi ảnh vào `<SKILL>`. Người dùng thường không rành kỹ thuật: tự chạy lệnh, trả lời ngắn.

## Điều kiện bắt buộc
- Chỉ dùng ảnh của chính người dùng, hoặc của người trưởng thành đã đồng ý. Không làm với người nổi tiếng, trẻ em, hay ảnh lấy trên mạng của người khác.
- Không làm ảnh gợi dục, hạ thấp, hoặc giả làm bằng chứng rằng ai đó đã ở một nơi hay một sự kiện có thật.
- Nhắc người dùng bật nhãn "Nội dung AI" khi đăng.
- Ảnh khuôn mặt sẽ được gửi lên dịch vụ tạo ảnh. Nói rõ điều này trước lần gửi đầu tiên.

## Quy trình
### 1. Chốt khuôn mặt
1. Xin 1 ảnh rõ mặt: nhìn gần thẳng, đủ sáng, không kính râm. Ảnh cúi đầu hoặc nghiêng nhiều sẽ cho mặt sai.
2. Vẽ thử 6–8 tấm khác kiểu tóc, ánh sáng, trang phục. Gửi người dùng chọn **1 tấm** ưng nhất. Họ muốn "đẹp hơn" thì chỉnh ở bước này.
3. Tấm được chọn trở thành **mặt chuẩn** cho mọi ảnh sau. Không quay lại dùng ảnh gốc, vì trộn 2 nguồn thì mặt sẽ trôi.

### 2. Chuẩn bị 2 ảnh mẫu
```
bash <SKILL>/scripts/chuan-bi-mat.sh <ảnh đã chọn> <x> <y> <rộng> <cao>
```
4 số là khung cắt quanh mặt (pixel, lấy cả tóc và cằm): xem ảnh để ước lượng. Ra `mat-chuan.jpg` (toàn ảnh) và `mat-chuan-can.jpg` (cận mặt). Mở cả 2 ảnh để kiểm. Gửi kèm cả 2 giữ mặt tốt hơn gửi 1.

### 3. Chọn bộ cảnh
Chép `<SKILL>/config/bo-canh.json` và `<SKILL>/config/nhan-vat.json` về thư mục làm việc rồi sửa:
- `nhan-vat.json`: người, kiểu tóc, linh vật (ví dụ con ngựa cho người tuổi Ngọ; để trống nếu không cần).
- `bo-canh.json`: mỗi bộ có 1 câu `phong_cach` chung và các `canh`. Mỗi cảnh ghi đủ **nơi chốn + ánh sáng + trang phục + biểu cảm**.

### 4. Vẽ
**Cách A, tự động qua Muse** (cần Node 22+, ffmpeg và trình duyệt đã đăng nhập, xem README):
```
node <SKILL>/scripts/ve.mjs A-do-thi-dem             # cả bộ, tấm nào có rồi thì bỏ qua
node <SKILL>/scripts/ve.mjs A-do-thi-dem 2-trong-xe  # 1 tấm
```
Ảnh ra `anh/<bộ>/<cảnh>.jpg`. Chạy tuần tự, không mở 2 lệnh cùng lúc. Vẽ thử 1 tấm và soi mặt trước khi chạy cả bộ.

**Cách B, công cụ khác:** `node <SKILL>/scripts/ve.mjs A-do-thi-dem --chi-in` in prompt từng cảnh. Dán vào công cụ có nhận ảnh mẫu, kèm 2 ảnh mặt chuẩn.

### 5. Soi rồi mới giao
```
bash <SKILL>/scripts/soi.sh A-do-thi-dem
```
Mở từng bảng ghép 2x2 và kiểm:
- Mặt có đúng mặt chuẩn không.
- Bàn tay: đủ 5 ngón, không có mảng da lạ.
- Con vật: đủ chân, đúng tỉ lệ. Gương và kính: bóng có khớp không.
- Đồ AI tự thêm: ly rượu, chữ, logo, xe đời mới trong cảnh xưa.
- Góc đầu và nụ cười có lặp lại qua cả bộ không.

Tấm hỏng thì xoá file rồi chạy lại đúng cảnh đó. Khi giao, nêu 3–5 tấm đẹp nhất và nói thẳng lỗi còn lại của từng tấm.

## Kinh nghiệm
- **Biểu cảm bị sao chép:** AI chép luôn góc nghiêng và nụ cười của ảnh mẫu. Prompt đã có câu cấm. Vẫn lặp thì ghi rõ hướng nhìn và biểu cảm trong từng cảnh.
- **Da nhựa:** các từ "perfect skin", "beautiful" làm ảnh giả. Prompt dùng lỗ chân lông, sợi tóc rơi, vân vải, hạt phim.
- **Mặt nhỏ thì mặt sai:** giữ khung từ thắt lưng trở lên, kể cả cảnh cưỡi ngựa.
- **Trang phục lịch sử** là AI sáng tạo, không đúng triều đại. Phải nói với người dùng nếu họ định dùng làm tư liệu.
- **Lệnh kẹt "Still sending":** thường do ảnh mẫu nặng. `chuan-bi-mat.sh` đã nén; script tự thử lại.
- **"Muse vẽ hỏng" cả 3 lần:** dịch vụ đang trục trặc, không phải do prompt. Nghỉ 15–30 phút rồi chạy lại.
- **Hết lượt:** script dừng hẳn. Chờ có lượt rồi chạy lại, các tấm đã xong được giữ nguyên.
