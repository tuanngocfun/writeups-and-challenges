class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        # Chuyển chuỗi thành mảng số nguyên (để thao tác nhanh hơn)
        digits = [int(ch) for ch in s]
        
        # Precompute P_mod[d]: P_mod[d][i] là giá trị của số được tạo thành từ s[0:i] mod d.
        P_mod = {}
        for d in range(1, 10):
            P = [0] * (n + 1)
            for i in range(n):
                P[i + 1] = (P[i] * 10 + digits[i]) % d
            P_mod[d] = P
        
        ans = 0
        
        # ---- Case d = 1, 2, 5: Với mỗi vị trí j mà digits[j] == d, có (j + 1) substring kết thúc tại j.
        for d in (1, 2, 5):
            for j in range(n):
                if digits[j] == d:
                    ans += (j + 1)
        
        # ---- Case d = 3 và d = 9: Sử dụng prefix mod và frequency count.
        for d in (3, 9):
            P = P_mod[d]
            freq = [0] * d
            freq[P[0]] = 1  # khởi tạo với prefix rỗng
            for j in range(n):
                if digits[j] == d:
                    # Số substring kết thúc tại j (với length >=1) mà giá trị mod d khớp điều kiện.
                    ans += freq[P[j + 1]]
                freq[P[j + 1]] += 1
        
        # ---- Case d = 4:
        # Quy tắc: Với L = 1 (chỉ có 1 chữ số), luôn hợp lệ nếu chữ số là 4.
        # Với L >= 2, giá trị của substring kết thúc tại j là: P_mod[4][j+1] (vì 10^L ≡ 0 mod4 với L>=2).
        P = P_mod[4]
        for j in range(n):
            if digits[j] == 4:
                if j >= 1 and P[j + 1] % 4 == 0:
                    # substring có 1 chữ số (luôn hợp lệ) cộng với tất cả substring có độ dài ≥2 bắt đầu từ [0, j-1]
                    ans += (j + 1)
                else:
                    ans += 1
        
        # ---- Case d = 6:
        # Với d = 6, ta có: 10 mod6 = 4 và 10^L ≡ 4 mod6 với L>=1.
        # Điều kiện: P_mod[6][j+1] ≡ 4 * P_mod[6][i] (mod6) cho substring s[i:j+1].
        P = P_mod[6]
        freq = [0] * 6
        freq[P[0]] = 1
        for j in range(n):
            if digits[j] == 6:
                r = P[j + 1]
                # Mapping: 0->0, 1->4, 2->2, 3->0, 4->4, 5->2.
                if r == 0:
                    ans += freq[0] + freq[3]
                elif r == 2:
                    ans += freq[2] + freq[5]
                elif r == 4:
                    ans += freq[1] + freq[4]
            freq[P[j + 1]] += 1
        
        # ---- Case d = 7:
        # Với d = 7, vì 10^(L) mod7 có chu kỳ 6, ta nhóm theo (index mod 6, remainder).
        P = P_mod[7]
        freq_dict = {}  # key: (i mod 6, remainder), value: count
        # Ban đầu, i = 0:
        freq_dict[(0, P[0])] = 1
        # Precompute 10^r mod7 cho r = 0..5 và các nghịch đảo của chúng mod7.
        pow7 = [1, 3, 2, 6, 4, 5]      # 10^r mod7
        inv_pow7 = [1, 5, 4, 6, 2, 3]    # vì ví dụ: 3*5 ≡ 15 ≡ 1 mod7
        for j in range(n):
            if digits[j] == 7:
                total = 0
                for r in range(6):
                    # Với substring s[i:j+1] có độ dài L = j - i + 1, đặt r = L mod6.
                    # Điều kiện: P[j+1] ≡ P[i] * 10^(r) mod7 
                    # Tương đương: P[i] ≡ P[j+1] * inv(10^(r)) mod7.
                    key = (((j + 1 - r) % 6), (P[j + 1] * inv_pow7[r]) % 7)
                    total += freq_dict.get(key, 0)
                ans += total
            key = ((j + 1) % 6, P[j + 1])
            freq_dict[key] = freq_dict.get(key, 0) + 1
        
        # ---- Case d = 8:
        # Với d = 8, vì 10 mod8 = 2, 10^2 mod8 = 4 và với L>=3, 10^L ≡ 0 mod8.
        # ⇒ Nếu s[j]=='8' thì:
        #  - Với L = 1: luôn hợp lệ.
        #  - Với L = 2: chỉ hợp lệ nếu số tạo bởi s[j-1:j+1] chia hết cho 8.
        #  - Với L >=3: hợp lệ nếu P_mod[8][j+1] ≡ 0, và số substring có độ dài ≥3 là (j - 1).
        P = P_mod[8]
        for j in range(n):
            if digits[j] == 8:
                contribution = 1  # L = 1 luôn hợp lệ.
                if j >= 1:
                    # Xét substring độ dài 2: s[j-1:j+1]
                    if ((P[j + 1] - (P[j - 1] * 4)) % 8) == 0:
                        contribution += 1
                if j >= 2:
                    # Với mọi substring có độ dài ≥3, điều kiện chỉ là P[j+1] ≡ 0 mod8.
                    if P[j + 1] % 8 == 0:
                        contribution += (j - 1)
                ans += contribution
        
        return ans

