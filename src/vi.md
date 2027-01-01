=== privacy
# Chính sách quyền riêng tư của Kati

**Ngày hiệu lực:** {DATE}
**Ứng dụng:** Kati AI Photo Editor (Android, gói `com.kati.photo`)
**Nhà cung cấp:** Nakarin Kachatan (Lingora Lab), Thái Lan ("chúng tôi")
**Liên hệ:** {EMAIL}

Kati là ứng dụng chỉnh ảnh. Hầu hết tính năng chạy hoàn toàn trên điện thoại của bạn. Chính sách này giải thích dữ liệu nào rời khỏi điện thoại, vì sao, và cách bạn xóa nó.

## 1. Tóm tắt
- **Chỉnh sửa trên máy:** chỉnh ảnh, công cụ làm đẹp, kiểu khuôn mặt, chỉnh dáng, xóa nền, ảnh thẻ, bộ lọc và ghép ảnh đều chạy trên điện thoại của bạn. Những ảnh này **không được gửi đến máy chủ của chúng tôi**.
- **Ảnh hồ sơ AI:** chỉ khi bạn dùng **Ảnh hồ sơ AI**, một ảnh bạn chọn mới được gửi đến máy chủ của chúng tôi và nhà cung cấp AI (OpenAI, hoặc fal làm dự phòng khi OpenAI không khả dụng hoặc quá tải) để tạo kết quả. Ảnh bị xóa sau khi xử lý.
- **Không cần tài khoản:** chúng tôi không hỏi tên, email hay số điện thoại. Ứng dụng dùng một mã ẩn danh tạo khi cài đặt.
- **Thanh toán:** Google Play xử lý mọi khoản thanh toán. Chúng tôi không bao giờ thấy thông tin thẻ của bạn.
- **Thống kê sử dụng:** đếm ẩn danh công cụ nào được dùng, để cải thiện ứng dụng. Bạn có thể tắt trong Cài đặt.
- **Báo cáo sự cố:** nếu ứng dụng bị dừng đột ngột, một báo cáo kỹ thuật không có ảnh hay thông tin cá nhân giúp chúng tôi sửa lỗi. Dùng chung nút bật/tắt với thống kê sử dụng.
- **Xóa bất cứ lúc nào:** tại **Tôi → Cài đặt → Xóa dữ liệu của tôi**.

## 2. Quyền truy cập ảnh và quyền ứng dụng
- Kati dùng trình chọn ảnh của Android. Ứng dụng chỉ thấy **những ảnh bạn chọn**, không phải toàn bộ thư viện.
- **Máy ảnh:** chỉ dùng khi bạn mở máy ảnh trong Kati.
- **Lưu ảnh:** ảnh đã lưu nằm trong `Pictures/Kati`, file PDF ảnh thẻ nằm trong `Documents/Kati`.
- Kati không xin quyền đọc toàn bộ ảnh hay tệp của bạn.
- **Bản sao lưu của Android:** trong phiên bản hiện tại (0.1.0), ảnh được giữ trong ứng dụng (bản "trước" cỡ nhỏ, ảnh chụp bằng camera của Kati và mặt nạ tách nền) có thể nằm trong bản sao lưu của Android lên **Google Drive của chính bạn**, nếu điện thoại đang bật sao lưu. Những ảnh này không được gửi đến máy chủ của chúng tôi. Phiên bản tiếp theo sẽ loại trừ chúng. Bạn có thể tắt sao lưu trong cài đặt điện thoại.

## 3. Dữ liệu chúng tôi xử lý
### 3.1 Ảnh dùng cho Ảnh hồ sơ AI
- **Những gì được gửi:** một ảnh duy nhất bạn chọn cho một kiểu Ảnh hồ sơ AI.
- **Gửi đến đâu:** máy chủ của chúng tôi trên Google Cloud tại Bangkok, Thái Lan, rồi đến OpenAI (nhà cung cấp ảnh AI chính của chúng tôi) để tạo kết quả. Khi OpenAI không khả dụng hoặc quá tải, chính ảnh đó sẽ được gửi đến fal (fal.ai, nhà cung cấp dự phòng của chúng tôi, chạy mô hình ảnh FLUX).
- **Lưu bao lâu:** chúng tôi xóa ảnh và kết quả khỏi máy chủ ngay sau khi xử lý. Chúng tôi không dùng ảnh của bạn để huấn luyện mô hình. OpenAI xử lý ảnh theo chính sách dữ liệu API của họ và có thể giữ dữ liệu API trong thời gian giới hạn để giám sát lạm dụng trước khi xóa. Khi dùng fal, chúng tôi yêu cầu fal không lưu yêu cầu và xóa tệp kết quả trong vòng 10 phút; fal xử lý ảnh theo [chính sách quyền riêng tư](https://fal.ai/privacy) của họ và có thể giữ một phần nhật ký dịch vụ.
- **Báo cáo kết quả:** nếu bạn nhấn "Báo cáo kết quả này", chúng tôi chỉ nhận kiểu, lý do bạn chọn và mã yêu cầu. Không bao giờ có ảnh.
- **Cơ sở pháp lý (EEA/Vương quốc Anh):** thực hiện dịch vụ bạn yêu cầu.

### 3.2 Mã ứng dụng ẩn danh và ảnh AI
- Chúng tôi dùng Firebase Anonymous Authentication để tạo một mã ngẫu nhiên cho lượt cài đặt của bạn.
- Máy chủ lưu mã này cùng số ảnh AI còn lại và danh sách lịch sử Ảnh hồ sơ AI (tên kiểu và ngày, không có ảnh).
- Nhờ vậy ảnh AI vẫn còn khi bạn mở lại ứng dụng. Mã này không gắn với tên hay tài khoản Google của bạn.

### 3.3 Mua hàng (Kati Premium)
- Google Play xử lý giao dịch mua.
- Để cấp ảnh AI Premium, máy chủ nhận mã giao dịch và mã sản phẩm từ ứng dụng rồi kiểm tra với Google Play.
- Chúng tôi lưu trạng thái gói, loại gói và ngày gia hạn cùng mã ẩn danh của bạn.
- Chúng tôi không nhận thông tin thanh toán của bạn.
- **Gói ảnh AI:** mua một lần qua Google Play (không phải gói đăng ký, không tự gia hạn). Máy chủ của chúng tôi nhận mã mua hàng và mã sản phẩm, kiểm tra với Google Play rồi cộng ảnh vào mã ẩn danh của bạn. Ảnh trong gói không hết hạn. Để bạn khôi phục gói sau khi xóa ứng dụng hoặc đổi điện thoại, máy chủ của chúng tôi cũng lưu mã đơn hàng Google Play của từng gói cùng mã ẩn danh của bạn.

### 3.4 Tính xác thực của ứng dụng và cài đặt
- **Xác thực ứng dụng:** chúng tôi dùng Firebase App Check để xác nhận yêu cầu đến từ ứng dụng thật, giúp ngăn lạm dụng ảnh AI.
- **Cài đặt từ xa:** chúng tôi dùng Firebase Remote Config để bật hoặc tắt tính năng. Việc này tải cài đặt về điện thoại, không tải dữ liệu cá nhân của bạn lên.
- **Nhật ký máy chủ:** khi ứng dụng liên hệ máy chủ của chúng tôi, nhật ký ghi lại địa chỉ IP, thời gian và chi tiết kỹ thuật của yêu cầu. Nhật ký được giữ không quá 30 ngày rồi tự động xóa và không bao giờ chứa ảnh.

### 3.5 Bản ghi chống lạm dụng
- Để ngăn lạm dụng Ảnh hồ sơ AI và việc khôi phục gói hoặc yêu cầu hoàn tiền lặp lại, máy chủ giữ một bộ đếm nhỏ gắn với mã ẩn danh và kết quả kiểm tra xác thực thiết bị.
- Bộ đếm này vẫn được giữ kể cả khi bạn dùng "Xóa dữ liệu của tôi". Nếu không, ai đó có thể đặt lại ứng dụng nhiều lần để lách các giới hạn này.
- Bộ đếm không chứa ảnh hay thông tin cá nhân.

### 3.6 Thống kê sử dụng (Firebase Analytics)
- **Chúng tôi thu thập:** sự kiện ẩn danh như mở ứng dụng, mở hoặc áp dụng một công cụ (chỉ tên công cụ), lưu ảnh (số công cụ đã dùng), mở trang Premium hoặc bảng gói (mở từ màn hình nào) và giao dịch mua hoàn tất.
- **Giao dịch mua:** khi giao dịch mua hoàn tất, Google Analytics tự động ghi lại mã sản phẩm, tên sản phẩm, giá, đơn vị tiền tệ và số lượng, cùng việc đó có phải là gói đăng ký, bản dùng thử miễn phí hay giá ưu đãi ban đầu hay không. Google Analytics không nhận thông tin thẻ hay thanh toán của bạn.
- **Không bao giờ thu thập:** ảnh của bạn, chữ bạn gõ, tên tệp hay vị trí GPS. Không dùng mã quảng cáo, không dùng Google Signals và không có mã người dùng gắn với bạn.
- **Vị trí gần đúng:** chúng tôi không thu thập vị trí GPS. Google Analytics ước tính quốc gia và thành phố gần đúng từ địa chỉ IP của bạn. Tắt công tắc thống kê bên dưới sẽ dừng việc này.
- **Lý do:** để biết mọi người dùng công cụ nào và cần cải thiện ứng dụng ở đâu. Cơ sở pháp lý (EEA/Vương quốc Anh): sự đồng ý của bạn. Nơi khác: lợi ích chính đáng của chúng tôi trong việc cải thiện ứng dụng.
- **EEA, Vương quốc Anh và Thụy Sĩ:** không thu thập gì trừ khi bạn đồng ý trong biểu mẫu đồng ý của Google.
- **Tắt:** **Tôi → Cài đặt → Gửi thống kê sử dụng ẩn danh**. Việc gửi dừng ngay. "Xóa dữ liệu của tôi" cũng đặt lại mã thống kê.
- **Lưu giữ:** 2 tháng trong Google Analytics, sau đó xóa.

### 3.7 Báo cáo sự cố (Firebase Crashlytics)
- **Chúng tôi thu thập:** khi ứng dụng bị dừng đột ngột hoặc một công cụ gặp lỗi: dòng điện thoại, phiên bản Android, phiên bản ứng dụng, vị trí xảy ra lỗi trong mã của ứng dụng, và chỉ các thông tin sau: công cụ đang mở, kích thước ảnh tính bằng pixel (ví dụ 4000×3000), tổng bộ nhớ của điện thoại và việc dùng GPU hay CPU. Crashlytics cũng thêm một mã cài đặt ngẫu nhiên không gắn với tên hay tài khoản của bạn.
- **Không bao giờ thu thập:** ảnh của bạn, chữ bạn gõ, tên tệp, đường dẫn tệp hay vị trí của bạn. Không có mã người dùng.
- **Lý do:** để tìm và sửa nguyên nhân ứng dụng bị dừng. Cơ sở pháp lý (EEA/Vương quốc Anh): sự đồng ý của bạn. Nơi khác: lợi ích chính đáng của chúng tôi để ứng dụng hoạt động tốt.
- **Dùng chung nút với thống kê sử dụng:** tắt **Gửi thống kê sử dụng ẩn danh** cũng dừng báo cáo sự cố và xóa các báo cáo chưa gửi. Ở EEA, Vương quốc Anh và Thụy Sĩ, không gửi gì trừ khi bạn đồng ý trong biểu mẫu đồng ý của Google.
- **Lưu giữ:** 90 ngày trong Firebase Crashlytics, sau đó xóa.

## 4. Những điều chúng tôi không làm
- Chúng tôi không bán dữ liệu cá nhân của bạn.
- Chúng tôi không tải lên thư viện ảnh hay bất kỳ ảnh nào bạn không chọn cho Ảnh hồ sơ AI.
- Chúng tôi không dùng ảnh của bạn để huấn luyện mô hình AI.
- Chúng tôi không dùng dữ liệu khuôn mặt để nhận dạng bạn. Các điểm khuôn mặt mà công cụ làm đẹp dùng được tính trên điện thoại và không được lưu hay gửi đi.
- Chúng tôi không dùng mã quảng cáo, và Kati không hiển thị quảng cáo.

## 5. Chia sẻ dữ liệu
- **Nhà cung cấp dịch vụ** giúp vận hành ứng dụng: Google (Firebase, Cloud Run, Google Play), OpenAI (tạo ảnh cho Ảnh hồ sơ AI) và fal (tạo ảnh AI dự phòng, khi OpenAI không khả dụng hoặc quá tải).
- **Báo cáo sự cố** được Google (Firebase Crashlytics) xử lý cho chúng tôi.
- **Lý do pháp lý:** chúng tôi có thể chia sẻ dữ liệu nếu pháp luật yêu cầu.
- **Chia sẻ do bạn chọn:** khi bạn chia sẻ ảnh hoặc clip trước/sau sang ứng dụng khác như TikTok, Instagram, Facebook hoặc X, chính sách quyền riêng tư của ứng dụng đó sẽ áp dụng.

## 6. Chuyển dữ liệu ra nước ngoài
- Máy chủ của chúng tôi ở Thái Lan. Google, OpenAI và fal có thể xử lý dữ liệu ở nước khác, gồm cả Hoa Kỳ.
- Khi cần, việc chuyển dữ liệu được bảo vệ bằng các điều khoản hợp đồng tiêu chuẩn của nhà cung cấp.

## 7. Thời gian lưu trữ
| Dữ liệu | Lưu bao lâu |
|---|---|
| Ảnh và kết quả Ảnh hồ sơ AI | Xóa ngay sau khi xử lý trên máy chủ |
| Danh sách lịch sử Ảnh hồ sơ AI | Đến khi bạn xóa hoặc dùng "Xóa dữ liệu của tôi" |
| Ảnh AI Premium và trạng thái gói | Giữ đến khi bạn yêu cầu chúng tôi xóa; hiện chưa có xóa tự động. Ảnh AI Premium quay lại khi bạn khôi phục giao dịch mua |
| Gói ảnh AI: ảnh còn lại và mã đơn hàng Google Play | Giữ để bạn có thể khôi phục, đến khi bạn yêu cầu chúng tôi xóa; hiện chưa có xóa tự động |
| Báo cáo kết quả (kiểu, lý do, mã yêu cầu) | Giữ đến khi bạn yêu cầu chúng tôi xóa; hiện chưa có xóa tự động |
| Bộ đếm chống lạm dụng | Giữ đến khi bạn yêu cầu chúng tôi xóa; hiện chưa có xóa tự động |
| Nhật ký máy chủ (có địa chỉ IP) | Không quá 30 ngày, sau đó tự động xóa |
| Thống kê sử dụng | 2 tháng (Google Analytics), sau đó xóa |
| Báo cáo sự cố | 90 ngày (Firebase Crashlytics), sau đó xóa |
| Dữ liệu trên điện thoại | Đến khi bạn xóa hoặc gỡ ứng dụng |

## 8. Lựa chọn và quyền của bạn
- **Xóa:** trong ứng dụng, vào **Tôi → Cài đặt → Xóa dữ liệu của tôi**. Thao tác này xóa mục yêu thích, cài đặt và lịch sử Ảnh hồ sơ AI trên điện thoại và trên máy chủ, đồng thời đặt lại mã thống kê. Ảnh đã lưu, gói Premium, ảnh AI còn lại và mã đơn hàng của các gói ảnh vẫn được giữ. Xem [Cách xóa dữ liệu của bạn](delete.html).
- **Thống kê sử dụng:** tắt tại **Tôi → Cài đặt → Gửi thống kê sử dụng ẩn danh**.
- **Báo cáo sự cố:** tắt bằng cùng nút đó. "Xóa dữ liệu của tôi" cũng xóa các báo cáo sự cố chưa gửi.
- **Gỡ cài đặt:** gỡ ứng dụng sẽ xóa toàn bộ dữ liệu ứng dụng trên điện thoại.
- **Quyền của bạn:** tùy nơi bạn sống (ví dụ GDPR ở EEA/Vương quốc Anh, PDPA ở Thái Lan, Indonesia hoặc Malaysia, LGPD ở Brazil, hay Nghị định bảo vệ dữ liệu cá nhân của Việt Nam), bạn có thể có quyền truy cập, sửa, xóa, phản đối hoặc hạn chế việc xử lý dữ liệu, và khiếu nại với cơ quan bảo vệ dữ liệu.
- Để thực hiện các quyền này, gửi email đến {EMAIL} với tiêu đề "Kati privacy".

## 9. Trẻ em
- Kati không dành cho trẻ dưới 13 tuổi, hoặc dưới độ tuổi tối thiểu tại quốc gia của bạn.
- Chúng tôi không cố ý thu thập dữ liệu của trẻ em. Nếu bạn cho rằng một trẻ em đã dùng Ảnh hồ sơ AI, hãy liên hệ để chúng tôi xóa dữ liệu liên quan.

## 10. Bảo mật
- **Khi truyền:** dữ liệu được mã hóa bằng HTTPS.
- **Trên máy chủ:** quyền truy cập bị giới hạn, khóa được giữ trong Google Secret Manager.
- Không có cách nào an toàn 100%, nhưng chúng tôi giữ lượng dữ liệu ít nhất có thể.

## 11. Thay đổi
Nếu thay đổi chính sách này, chúng tôi sẽ cập nhật ngày hiệu lực và, với thay đổi quan trọng, thông báo cho bạn trong ứng dụng.

## 12. Liên hệ
Nakarin Kachatan (Lingora Lab) · Thái Lan · {EMAIL}

=== terms
# Điều khoản sử dụng Kati

**Ngày hiệu lực:** {DATE}
**Nhà cung cấp:** Nakarin Kachatan (Lingora Lab), Thái Lan ("chúng tôi")
**Liên hệ:** {EMAIL}

Khi tải hoặc dùng Kati ("ứng dụng"), bạn đồng ý với các Điều khoản này. Nếu không đồng ý, vui lòng không dùng ứng dụng. [Chính sách quyền riêng tư](privacy.html) giải thích cách chúng tôi xử lý dữ liệu.

## 1. Ai được dùng Kati
- Bạn phải từ 13 tuổi trở lên, hoặc đủ độ tuổi tối thiểu tại quốc gia của bạn.
- Nếu dưới 18 tuổi, bạn cần cha mẹ hoặc người giám hộ cho phép để mua Kati Premium.

## 2. Ảnh của bạn
- **Bạn vẫn là chủ sở hữu** các ảnh bạn chỉnh và kết quả bạn tạo.
- **Chúng tôi dùng ảnh để làm gì:** chỉ để cung cấp tính năng bạn yêu cầu. Phần lớn việc chỉnh sửa diễn ra trên điện thoại của bạn.
- **Ảnh hồ sơ AI:** khi dùng Ảnh hồ sơ AI, bạn cho phép chúng tôi và nhà cung cấp AI xử lý có giới hạn ảnh bạn chọn, chỉ để tạo kết quả. Sau đó chúng tôi xóa ảnh như mô tả trong Chính sách quyền riêng tư.
- **Trách nhiệm của bạn:** bạn phải có quyền sử dụng mọi ảnh bạn chỉnh, bao gồm có sự đồng ý của người trong ảnh.

## 3. Sử dụng được chấp nhận
Bạn đồng ý không dùng Kati để:
- chỉnh hoặc chia sẻ ảnh người khác theo cách quấy rối, làm nhục hoặc lừa dối họ, hoặc khi chưa được họ cho phép trong trường hợp cần sự đồng ý;
- tạo nội dung tình dục liên quan đến người dưới 18 tuổi, hoặc nội dung tình dục về người thật mà không có sự đồng ý của họ;
- mạo danh người khác, làm giấy tờ tùy thân giả hoặc lừa đảo. Công cụ ảnh thẻ chỉ để làm ảnh thật của chính bạn cho hồ sơ chính thức;
- vi phạm pháp luật hoặc xâm phạm bản quyền, nhãn hiệu hay quyền riêng tư của bất kỳ ai;
- dịch ngược, sao chép hoặc bán lại ứng dụng, lạm dụng ảnh AI, hoặc tìm cách lách giao dịch mua hay kiểm tra bảo mật.

Chúng tôi có thể tạm ngừng tính năng AI cho lượt cài đặt vi phạm các quy tắc này. Bạn có thể báo cáo kết quả AI bằng "Báo cáo kết quả này".

## 4. Ảnh đã chỉnh và kết quả AI
- Công cụ làm đẹp, chỉnh khuôn mặt, chỉnh dáng và AI thay đổi ngoại hình. Kết quả là chỉnh sửa sáng tạo, không phải hình ảnh thật. Hãy cân nhắc khi chia sẻ.
- Kết quả AI được tạo tự động và có thể có lỗi. Chúng tôi không bảo đảm một kết quả cụ thể nào.
- **Ảnh thẻ:** chúng tôi làm theo quy định kích thước đã công bố, nhưng mỗi cơ quan tự quyết định ảnh nào được chấp nhận. Hãy kiểm tra yêu cầu hiện hành của nơi bạn nộp hồ sơ. Chúng tôi không chịu trách nhiệm nếu ảnh bị từ chối.

## 5. Kati Premium và ảnh AI
- **Gói đăng ký:** Kati Premium được bán qua Google Play dưới dạng gói tự gia hạn (theo tuần, tháng hoặc năm). Giá hiển thị trong ứng dụng và trên Google Play trước khi bạn mua.
- **Thanh toán:** Google Play trừ tiền tài khoản của bạn khi xác nhận mua và vào đầu mỗi kỳ gia hạn, trừ khi bạn hủy ít nhất 24 giờ trước khi kỳ kết thúc.
- **Hủy:** bạn có thể hủy bất cứ lúc nào trong Google Play → Thanh toán và gói thuê bao. Bạn vẫn dùng Premium đến hết kỳ đã trả tiền.
- **Hoàn tiền:** theo chính sách hoàn tiền của Google Play. Chúng tôi không thể hoàn tiền trực tiếp.
- **Dùng thử miễn phí:** nếu có dùng thử, gói sẽ chuyển thành gói trả phí khi hết hạn dùng thử, trừ khi bạn hủy trước.
- **Ảnh AI và dùng thử miễn phí:** thời gian dùng thử miễn phí không có ảnh AI. Ảnh AI bắt đầu từ kỳ trả phí đầu tiên.
- **Ảnh AI:** Premium cấp ảnh AI cho mỗi kỳ thanh toán (hằng tháng hoặc hằng tuần) như hiển thị trong ứng dụng. Ảnh AI Premium chưa dùng không được cộng dồn sang kỳ sau. Ảnh AI không có giá trị quy đổi thành tiền, không được chuyển nhượng cho người khác hay bán. Ảnh AI Premium sẽ quay lại trên lượt cài đặt mới khi bạn khôi phục giao dịch mua.
- **Gói ảnh AI:** gói là giao dịch mua một lần qua Google Play, không phải gói đăng ký và không tự gia hạn. Google Play hiển thị giá trước khi bạn mua. Ảnh trong gói không hết hạn, không có giá trị quy đổi thành tiền và không được chuyển nhượng cho người khác. Nếu xóa ứng dụng hoặc đổi điện thoại, bạn có thể khôi phục số ảnh còn lại trong gói bằng mã đơn hàng Google Play tại **Tôi → Cài đặt → Khôi phục gói ảnh AI**. Gói giá thành viên chỉ dành cho thành viên Premium: nếu mua khi không có Premium, gói không cho ảnh và được hoàn tiền qua Google Play. Thanh toán đang chờ sẽ cho ảnh khi Google Play xác nhận.
- **Thay đổi:** chúng tôi có thể thay đổi tính năng hoặc giá Premium trong tương lai. Thay đổi giá sẽ tuân theo quy định thông báo của Google Play.

## 6. Phiên bản miễn phí
- Phiên bản miễn phí có thể thêm logo Kati vào ảnh đã lưu.
- Một số công cụ cho phép bạn thử tính năng Premium trước khi lưu. Muốn lưu cần có Premium.

## 7. Ứng dụng của chúng tôi
- Kati, thiết kế, logo và linh vật (Mochi) thuộc về chúng tôi.
- Chúng tôi cấp cho bạn giấy phép cá nhân, không độc quyền, không thể chuyển nhượng để dùng ứng dụng cho mục đích cá nhân phi thương mại, đồng thời được dùng thương mại các ảnh do chính bạn chỉnh, như ảnh sản phẩm cho cửa hàng.
- Kati có các thành phần mã nguồn mở theo giấy phép riêng, liệt kê tại Cài đặt → Giấy phép mã nguồn mở.

## 8. Dịch vụ bên thứ ba
- Kati dùng dịch vụ của Google (Google Play, Firebase), OpenAI và fal.
- Khi bạn chia sẻ sang ứng dụng như TikTok, Instagram, Facebook hoặc X, điều khoản của ứng dụng đó sẽ áp dụng. Chúng tôi không chịu trách nhiệm về các dịch vụ đó.

## 9. Miễn trừ
Kati được cung cấp "nguyên trạng" và "tùy theo khả năng sẵn có". Trong phạm vi pháp luật cho phép, chúng tôi không bảo đảm ứng dụng không có lỗi, luôn hoạt động hoặc phù hợp cho một mục đích cụ thể.

## 10. Giới hạn trách nhiệm
- Trong phạm vi pháp luật cho phép, chúng tôi không chịu trách nhiệm về thiệt hại gián tiếp hoặc hệ quả, hay việc mất dữ liệu hoặc ảnh. Hãy sao lưu những ảnh quan trọng.
- Tổng trách nhiệm của chúng tôi đối với bạn giới hạn ở số tiền bạn đã trả cho Kati Premium và gói ảnh AI trong 12 tháng trước khi khiếu nại.
- Không điều gì trong Điều khoản này hạn chế các quyền của bạn theo luật bảo vệ người tiêu dùng mà không thể từ bỏ.

## 11. Ngừng sử dụng
- Bạn có thể ngừng dùng Kati bất cứ lúc nào bằng cách gỡ cài đặt. Nhớ hủy gói đăng ký trong Google Play.
- Chúng tôi có thể ngừng cung cấp ứng dụng hoặc một số tính năng. Nếu ngừng một tính năng trả phí, chúng tôi sẽ cố gắng báo trước hợp lý.

## 12. Thay đổi Điều khoản
- Chúng tôi có thể cập nhật các Điều khoản này. Chúng tôi sẽ đổi ngày hiệu lực và, với thay đổi quan trọng, thông báo trong ứng dụng.
- Nếu bạn tiếp tục dùng Kati sau khi thay đổi có hiệu lực, bạn chấp nhận Điều khoản mới.

## 13. Luật áp dụng
- Các Điều khoản này tuân theo pháp luật Thái Lan.
- Nếu bạn là người tiêu dùng sống ở nước khác, bạn vẫn được luật địa phương bảo vệ.

## 14. Liên hệ
Nakarin Kachatan (Lingora Lab) · Thái Lan · {EMAIL}

=== delete
# Cách xóa dữ liệu Kati của bạn

**Ứng dụng:** Kati AI Photo Editor (gói `com.kati.photo`) · **Nhà cung cấp:** Nakarin Kachatan (Lingora Lab)

## Xóa trong ứng dụng
1. Mở Kati và nhấn **Tôi** ở phía dưới.
2. Nhấn **Cài đặt** (biểu tượng bánh răng).
3. Cuộn xuống và nhấn **Xóa dữ liệu của tôi**.
4. Đọc danh sách rồi nhấn **Xóa dữ liệu**. Cần kết nối internet.

## Những gì bị xóa
- Mục yêu thích (bộ lọc, kiểu, công thức) và mọi cài đặt trên điện thoại.
- Lịch sử Ảnh hồ sơ AI, trên điện thoại và trên máy chủ của chúng tôi.
- Mã thống kê sử dụng ẩn danh (tạo mã mới).
- Báo cáo sự cố trên điện thoại chưa được gửi.

## Những gì được giữ lại
- Ảnh bạn đã lưu vào điện thoại (xóa trong thư viện ảnh).
- Gói Premium của bạn (quản lý hoặc hủy trong Google Play → Thanh toán và gói thuê bao).
- Ảnh AI còn lại, các gói ảnh AI cùng mã đơn hàng Google Play (để có thể khôi phục), và một bộ đếm chống lạm dụng nhỏ không có ảnh hay thông tin cá nhân (giữ đến khi bạn yêu cầu chúng tôi xóa; hiện chưa có xóa tự động).
- Nhật ký máy chủ có địa chỉ IP của bạn (tự động xóa trong vòng 30 ngày).
- Trong phiên bản hiện tại (0.1.0), bản sao ảnh trong ứng dụng mà Android có thể đã sao lưu lên Google Drive của chính bạn. Bạn có thể xóa trong phần cài đặt sao lưu của Google Drive.

Ảnh dùng cho Ảnh hồ sơ AI không bao giờ được giữ: ảnh bị xóa khỏi máy chủ ngay sau khi tạo xong.

## Khi không còn ứng dụng
Nếu bạn không còn ứng dụng, hãy gửi email đến **{EMAIL}** với tiêu đề "Kati delete my data". Chúng tôi trả lời trong vòng 30 ngày. Gỡ ứng dụng sẽ xóa toàn bộ dữ liệu ứng dụng trên điện thoại.

[Chính sách quyền riêng tư](privacy.html) · [Điều khoản sử dụng](terms.html)
