# Kiểm tra trạng thái review của Gwen

Tài liệu dùng cho một PR thử nghiệm, không thay đổi logic Django hoặc cơ sở dữ liệu.

## Cách kiểm tra

1. Mở PR chứa thay đổi này trong repository đã cài GitHub App Gwen.
2. Dùng tài khoản được phép gọi bot, tạo comment mới: `@gwen review`.
3. Chờ bot hoàn tất review và kiểm tra kết quả trong phần review của PR.
4. Nếu bot không phát hiện BLOCKER, xác nhận GitHub hiển thị trạng thái Approved của tài khoản bot. Chữ Approve trong nội dung comment chưa đủ để xác nhận trạng thái này.
5. Nếu bot phát hiện BLOCKER, kiểm tra nội dung Request changes và xử lý trước khi thử lại.

Gợi ý không chặn merge có thể đi kèm review Approve. Bot không tự merge PR; các kiểm tra CI và quy tắc bảo vệ nhánh vẫn áp dụng.

Không cần chạy migration hoặc khởi động Django cho thay đổi tài liệu này. Có thể đóng PR sau khi hoàn tất kiểm tra.
