# Quy tắc chung cho các trợ lý AI cùng làm kho này (Claude, Gemini…)

Web học tiếng Trung cho một người dùng, chạy tại 68.trxavc.com. Đẩy lên nhánh `main` là web tự cập nhật sau khoảng một phút.

## Trước khi sửa
1. `git pull --rebase` trước, rồi đọc `git log -5`. Trợ lý khác có thể vừa đẩy.
2. Sửa xong phần nào đẩy phần đó, mỗi lần một việc. Không `push --force`, không ghi đè kho bằng file zip.

## Không được làm
- Không đưa key, mật khẩu, địa chỉ IP hay đường dẫn máy cá nhân vào kho. Kho này công khai.
- Không đưa câu, bài khóa, bản dịch hay file âm thanh của giáo trình vào kho. Câu ví dụ phải tự viết.
- Không nới lớp khóa trong `functions/_middleware.js`, không mở CORS `*`.
- Không đổi giao diện, tên thương hiệu, favicon khi chủ web chưa yêu cầu.

## Bài học
- Nguồn nằm ở `tools/lessons/hskN.py`. Đừng sửa tay `data/lessons/*.json`: chạy `python3 tools/lessons/build.py` để tạo lại. HSK 4–6 thì sửa `hsk4_data_a.py`… rồi chạy `build456.py`. Các công cụ này tự thêm pinyin, biến điệu và báo lỗi từ lạ.
- Từ của mỗi cấp phải nằm trong đúng một bài. Câu điền có 3 lựa chọn khác nhau và chỉ một đáp án đúng.
- Giải thích bằng tiếng Việt, ngắn, dễ hiểu cho người học từ số 0.

## Giọng đọc
Giọng mặc định là giọng có sẵn của trình duyệt. Người dẫn là Yu-shu, đừng bỏ. Không tự đọc hướng dẫn bằng tiếng Việt. Giọng AI chạy qua `server.py` trên máy là tùy chọn.

## Ghi chú bàn giao
Ghi trong nội dung commit: đã làm gì, đã thử gì, còn gì chưa chắc.
