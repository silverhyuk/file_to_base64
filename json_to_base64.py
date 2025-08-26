import base64
import json

def json_file_to_base64(file_path):
    """
    JSON 파일을 읽어서 Base64 형태로 변환합니다.
    
    Args:
        file_path (str): JSON 파일 경로
        
    Returns:
        str: Base64로 인코딩된 문자열
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            file_content = file.read()
        
        # 문자열을 바이트로 변환 후 Base64 인코딩
        base64_encoded = base64.b64encode(file_content.encode('utf-8')).decode('utf-8')
        
        return base64_encoded
    
    except FileNotFoundError:
        print(f"파일을 찾을 수 없습니다: {file_path}")
        return None
    except Exception as e:
        print(f"오류가 발생했습니다: {e}")
        return None

if __name__ == "__main__":
    # JSON 파일 경로
    json_file_path = "wb-sandbox-331203-12a0190e9eb3.json"
    
    # Base64로 변환
    base64_result = json_file_to_base64(json_file_path)
    
    if base64_result:
        print("Base64 변환 결과:")
        print(base64_result)
        
        # 결과를 파일로 저장 (선택사항)
        with open("base64_output.txt", "w") as output_file:
            output_file.write(base64_result)
        print("\nBase64 결과가 'base64_output.txt' 파일에 저장되었습니다.")