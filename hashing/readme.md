Tuyệt vời. Mình đã đọc đề bài trong PDF bạn gửi, chạy code để tính MD5, SHA-256 và PBKDF2-HMAC cho hai dãy byte, rồi phân tích kỹ kết quả + đối chiếu với tài liệu/slide từ các nguồn học thuật uy tín và blog kỹ thuật.



[Download the summary CSV](sandbox:/mnt/data/hashing_exercise_summary.csv) · [Download PBKDF2 experiments CSV](sandbox:/mnt/data/pbkdf2_experiments.csv)

---

# 1) Kết quả chạy code (đã hiển thị ở 2 bảng)

**Tóm tắt quan trọng từ bảng “Hashing Exercise — Summary”:**

* `len(seq1)=len(seq2)=128` bytes; khác nhau đúng **6 bit** (6 byte khác nhau nhưng mỗi byte chỉ lật 1 bit).
* **MD5(seq1) = MD5(seq2) = `79054025255fb1a26e4bc422aef54eb4` (trùng nhau)** → đây là một cặp va chạm MD5 “kinh điển”. ([mscs.dal.ca][1], [Stack Overflow][2])
* **SHA-256(seq1)** = `8d1223…ffc98` và **SHA-256(seq2)** = `b9fef2…a617d` (khác hẳn nhau) → ứng xử “ổn”, phù hợp kỳ vọng của hàm băm an toàn (một vài bit đổi → băm thay đổi toàn cục). Tham chiếu độ mạnh: SHA-256 có **128-bit collision security** theo giới hạn birthday. ([NIST Technical Series][3])

**Tóm tắt từ bảng “PBKDF2 Experiments — Detailed Results”:**

* Cùng **input** nhưng **đổi salt** hoặc **đổi iterations** → **derived key** thay đổi hoàn toàn (đúng đặc tính PBKDF2). ([IETF Datatracker][4])
* **Tăng iterations** từ 10k → 100k → 200k làm thời gian chạy tăng gần **tuyến tính** (work factor), đúng khuyến nghị “chọn work factor đủ chậm \~<1s/lần kiểm mật khẩu”. ([OWASP Cheat Sheet Series][5])
* Đổi **PRF** (HMAC-SHA-256 ↔ HMAC-MD5) cho khóa dẫn xuất **ra kết quả khác nhau**; tiêu chuẩn và khuyến nghị hiện hành yêu cầu **HMAC-SHA-256/512**, không dùng MD5 vì không còn được phê chuẩn. ([IETF Datatracker][4])

---

# 2) Phân tích: câu 1 – MD5

**“Bạn nhận ra điều gì? Quy tắc nào của hàm băm bị vi phạm?”**

* Hai thông điệp **khác nhau** nhưng cho **cùng mã băm MD5** ⇒ **vi phạm tính kháng va chạm (collision resistance)** – thuộc tính cốt lõi của hàm băm mật mã. Đây là cặp va chạm nổi tiếng, được dùng rộng rãi trong giảng dạy/demonstration; nhiều giáo trình và bài viết học thuật đã trích dẫn chính mã băm `79054025…4eb4`. ([mscs.dal.ca][1], [Goldsmiths Research Online][6])
* MD5 đã bị phá vỡ thực tế nhiều năm (collisions, chosen-prefix collisions, rogue CA certificate 2008, Flame 2012…). Vì thế MD5 **không còn phù hợp** cho mục đích mật mã. ([Columbia Computer Science][7], [Marc Stevens][8], [Wikipedia][9])

**Bằng chứng/học liệu uy tín:**

* **Peter Selinger (Dalhousie Univ.)** – trang demo “MD5 Collision”, nêu rõ chính cặp 128-byte tạo ra `79054025…4eb4`. ([mscs.dal.ca][1])
* **Marc Stevens (CWI/HashClash)** – công bố & phần mềm tạo **chosen-prefix collisions** cho MD5 (thực tế hóa tấn công rogue CA). ([Marc Stevens][10])
* **CS/Columbia** – slide tổng hợp: 2008 rogue SSL cert, 2012 Flame sử dụng va chạm MD5. ([Columbia Computer Science][7])

> Lưu ý: ví dụ này **không** chứng minh phá vỡ tiền ảnh (preimage) hay tiền ảnh thứ hai (second-preimage); nó **chỉ ra va chạm** – nhưng vậy là đủ để MD5 bị xem là “broken” cho mục đích bảo mật. ([IETF Datatracker][11])

---

# 3) Phân tích: câu 2 – SHA-256

* Với **6 bit** thay đổi giữa `seq1` và `seq2`, SHA-256 cho ra **hai băm hoàn toàn khác** (xem bảng) – phù hợp tính “avalanche”.
* Theo NIST SP 800-107r1, SHA-256 có **độ mạnh va chạm kỳ vọng \~128 bit**, và **preimage/second-preimage \~256 bit** – hiện **chưa có va chạm thực tiễn** được công bố đối với SHA-2. Vì vậy **SHA-256 phù hợp hơn** MD5 cho tiêu chí hàm băm mật mã. ([NIST Technical Series][3], [NIST CSRC][12])
* Tài liệu giảng dạy (Berkeley CS161) cũng nêu rõ: **MD5, SHA-1 hỏng; dùng SHA-2/SHA-3** và HMAC-SHA-256 cho integrity. ([inst.eecs.berkeley.edu][13], [Computer Security][14])

---

# 4) Phân tích: câu 3 – PBKDF2-HMAC (thử tham số)

**Bạn hỏi:** “Cùng input nhưng tham số khác thì sao? Làm sao kéo dài thời gian brute-force?”

* **PBKDF2** (PKCS #5 / RFC 8018) nhận các tham số cốt lõi: **PRF (HMAC-hash)**, **salt**, **iterationCount**, **dkLen**.

  * **Đổi salt** ⇒ output khác hoàn toàn (chống rainbow table, chống phân tích trùng mật khẩu).
  * **Tăng iterations** ⇒ chi phí tính toán tăng **gần tuyến tính**, làm chậm brute-force offline.
  * **Đổi PRF** (vd HMAC-SHA-256 vs HMAC-MD5) ⇒ output khác; khuyến nghị **HMAC-SHA-256/512**, **không** dùng MD5. ([IETF Datatracker][4], [OWASP Cheat Sheet Series][5])
* **Khuyến nghị hiện hành (OWASP, 2025):** nếu buộc dùng PBKDF2 (FIPS), đặt **≥ 600,000 vòng với HMAC-SHA-256**; ngoài ra OWASP ưu tiên **Argon2id** (nhớ là bài này đang thực hành PBKDF2, nhưng phương án tốt hơn cho hệ thống mới là Argon2id – memory-hard). ([OWASP Cheat Sheet Series][5])

> Trong bảng kết quả, bạn sẽ thấy:
> • Cùng `seq1` + cùng salt nhưng **100k** vs **200k** vòng → thời gian gần **x2** và khóa dẫn xuất khác nhau.
> • **Đổi salt** từ `NaCl` sang `pepper` (giữ nguyên vòng) → khóa dẫn xuất đổi hoàn toàn.
> • **PRF HMAC-MD5** cho ra khóa khác **HMAC-SHA-256**; về chuẩn mực bảo mật, **tránh MD5** ngay cả trong HMAC nếu muốn tuân thủ FIPS/NIST. ([IETF Datatracker][4])

---

# 5) Giải thích code (đã chạy)

* **Parse dãy hexa nhiều dòng** → lọc ký tự hexa, `bytes.fromhex`.
* **Đo “độ khác”** giữa 2 dãy: đếm **byte khác** và **tổng bit lật** bằng `bit_count()`.
* **Băm**: tính `MD5`, `SHA-256` cho `seq1`, `seq2` và so sánh.
* **PBKDF2**: gọi `hashlib.pbkdf2_hmac(PRF, password, salt, iterations, dklen)` với nhiều cấu hình (10k/100k/200k vòng; salt khác nhau; PRF md5/sha256; dkLen 32/64), đo thời gian bằng `perf_counter` → xuất bảng.
* **Xuất CSV** để bạn tiện nhúng vào báo cáo/lab.

---

# 6) Tài liệu tham khảo (blog + slide đại học + chuẩn)

* **RFC 8018 (PKCS #5 v2.1)** – đặc tả PBKDF2, tham số `salt/iterations/dkLen/PRF`. ([IETF Datatracker][4])
* **NIST SP 800-107r1** – độ mạnh bảo mật của SHA-2; SHA-256 có collision security \~128 bit. ([NIST Technical Series][3])
* **OWASP Password Storage Cheat Sheet (2025)** – khuyến nghị **PBKDF2-HMAC-SHA-256 ≥ 600k** vòng; ưu tiên **Argon2id** cho hệ thống mới; work-factor \~<1s. ([OWASP Cheat Sheet Series][5])
* **Dalhousie Univ. (Peter Selinger)** – **MD5 Collision Demo** kèm cặp 128-byte cho ra `79054025…4eb4`. ([mscs.dal.ca][1])
* **Marc Stevens / HashClash** – công bố & công cụ **chosen-prefix collisions** cho MD5. ([Marc Stevens][10])
* **CS/Columbia slides** – tổng hợp mốc tấn công MD5 (rogue CA, Flame). ([Columbia Computer Science][7])
* **Berkeley CS161** – slide/giáo trình: **MD5, SHA-1 đã hỏng; dùng SHA-2/SHA-3 & HMAC-SHA-256**. ([inst.eecs.berkeley.edu][13], [Computer Security][14])
* **Wikipedia PBKDF2 (tổng hợp, cập nhật)** – lịch sử & minh họa tham số (tham chiếu bổ sung, không thay thế chuẩn). ([Wikipedia][15])
* **RFC 6151** – cập nhật cảnh báo **MD5/HMAC-MD5** (không còn phù hợp trong bối cảnh hiện đại). ([IETF Datatracker][11])

---

# 7) Kết luận ngắn gọn

* Cặp dữ liệu bài cho thấy **va chạm MD5** rõ ràng ⇒ **MD5 vi phạm collision resistance**.
* **SHA-256** cho kết quả khác biệt mạnh đối với thay đổi nhỏ ⇒ phù hợp dùng làm **hàm băm mật mã** hiện nay.
* **PBKDF2-HMAC**: thay **salt/iterations/PRF** cho ra khóa khác nhau; **tăng iterations** để kéo dài thời gian brute-force; theo **OWASP 2025**, nếu buộc PBKDF2 thì đặt **≥ 600k vòng (HMAC-SHA-256)**, còn mới triển khai nên **Argon2id**.

Nếu bạn muốn, mình có thể gói các bảng + giải thích thành một **notebook** hoặc **report PDF** (kèm trích dẫn) để nộp lab.

[1]: https://www.mscs.dal.ca/~selinger/md5collision/?utm_source=chatgpt.com "Peter Selinger: MD5 Collision Demo"
[2]: https://stackoverflow.com/questions/933497/create-your-own-md5-collisions?utm_source=chatgpt.com "algorithm - Create your own MD5 collisions"
[3]: https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-107r1.pdf?utm_source=chatgpt.com "Recommendation for Applications Using Approved Hash ..."
[4]: https://datatracker.ietf.org/doc/html/rfc8018?utm_source=chatgpt.com "RFC 8018 - PKCS #5: Password-Based Cryptography Specification ..."
[5]: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html "Password Storage - OWASP Cheat Sheet Series"
[6]: https://research.gold.ac.uk/33410/1/paper_en_v1.pdf?utm_source=chatgpt.com "A Comprehensive Review on Broken Hashing Algorithms"
[7]: https://www.cs.columbia.edu/~suman/security_1/crypto_summary.pdf?utm_source=chatgpt.com "Cryptographic Hash Functions"
[8]: https://marc-stevens.nl/research/hashclash/rogue-ca/?utm_source=chatgpt.com "MD5 considered harmful today - Marc Stevens"
[9]: https://en.wikipedia.org/wiki/MD5?utm_source=chatgpt.com "MD5"
[10]: https://marc-stevens.nl/research/hashclash/?utm_source=chatgpt.com "HashClash - Marc Stevens"
[11]: https://datatracker.ietf.org/doc/rfc6151/?utm_source=chatgpt.com "RFC 6151 - Updated Security Considerations for the MD5 ..."
[12]: https://csrc.nist.gov/files/pubs/sp/800/107/r1/final/docs/draft_revised_sp800-107.pdf?utm_source=chatgpt.com "NIST SP 800-107 Draft, Recommendation for Applications ..."
[13]: https://inst.eecs.berkeley.edu/~cs161/fa18/lectures/lec06_crypto_integrity.pdf?utm_source=chatgpt.com "Integrity, Hashes, & \"Random\" Numbers"
[14]: https://textbook.cs161.org/crypto/hashes.html?utm_source=chatgpt.com "Cryptographic Hashes - Computer Security - CS 161"
[15]: https://en.wikipedia.org/wiki/PBKDF2?utm_source=chatgpt.com "PBKDF2"

