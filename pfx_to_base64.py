import base64

def pfx_file_to_base64(file_path):
    """
    PFX 인증서 파일을 읽어서 Base64 형태로 변환합니다.

    Args:
        file_path (str): PFX 파일 경로

    Returns:
        str: Base64로 인코딩된 문자열
    """
    try:
        # 바이너리 모드로 파일 읽기
        with open(file_path, 'rb') as file:
            file_content = file.read()

        # Base64 인코딩
        base64_encoded = base64.b64encode(file_content).decode('utf-8')

        return base64_encoded

    except FileNotFoundError:
        print(f"파일을 찾을 수 없습니다: {file_path}")
        return None
    except Exception as e:
        print(f"오류가 발생했습니다: {e}")
        return None

if __name__ == "__main__":
    # PFX 파일 경로
    pfx_file_path = "jihong.kim@wirebarley.com.pfx"

    # Base64로 변환
    base64_result = pfx_file_to_base64(pfx_file_path)

    if base64_result:
        print("Base64 변환 결과:")
        print(base64_result)
        print(f"\n문자열 길이: {len(base64_result)}")

        # 결과를 파일로 저장
        output_filename = "pfx_base64_output.txt"
        with open(output_filename, "w") as output_file:
            output_file.write(base64_result)
        print(f"\nBase64 결과가 '{output_filename}' 파일에 저장되었습니다.")