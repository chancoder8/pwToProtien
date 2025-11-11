import os


# 아미노산 코드 20종 정의
AMINO_ACIDS = [
    'A', 'C', 'D', 'E', 'F',
    'G', 'H', 'I', 'K', 'L',
    'M', 'N', 'P', 'Q', 'R',
    'S', 'T', 'V', 'W', 'Y'
]

# 2문자(ASCII 코드) → k-mer 매핑 테이블 생성
def generate_kmer_map(k=2):
    mapping = {}
    combos = []
    # 모든 가능한 k-mer 조합 생성
    def backtrack(current):
        if len(current) == k:
            combos.append(''.join(current))
            return
        for aa in AMINO_ACIDS:
            backtrack(current + [aa])
    backtrack([])

    # ASCII 문자마다 하나씩 매핑
    ascii_chars = [chr(i) for i in range(33, 127)]  # 공백 제외
    for i, ch in enumerate(ascii_chars):
        mapping[ch] = combos[i]

    return mapping


# 문자열 → 아미노산 서열 변환 함수
def password_to_sequence(password, mapping):
    sequence = ""
    for ch in password:
        if ch in mapping:
            sequence += mapping[ch]
        else:
            # 허용되지 않는 문자는 X로 대체
            sequence += "X"
    return sequence


# FASTA 형식으로 저장
def save_fasta(sequence, filename="output.fasta"):
    with open(filename, "w") as f:
        f.write(">encoded_password_protein\n")  # FASTA 헤더
        # 60자 단위로 줄바꿈 (표준 FASTA 포맷)
        for i in range(0, len(sequence), 60):
            f.write(sequence[i:i+60] + "\n")
    print(f"[✅] FASTA 파일 저장 완료: {os.path.abspath(filename)}")


# 5메인 실행부
if __name__ == "__main__":
    password = input("비밀번호를 입력하세요: ")

    # 매핑 테이블 생성
    mapping = generate_kmer_map(k=3)

    # 아미노산 서열 변환
    seq = password_to_sequence(password, mapping)
    print(f"\n 변환된 아미노산 서열:\n{seq}\n")

    # FASTA 파일 저장
    save_fasta(seq)