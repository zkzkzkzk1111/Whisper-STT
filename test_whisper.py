import whisper
import os
import sys
from pathlib import Path

if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def transcribe_audio(audio_path, model_size="base", language="ko"):

    if not os.path.exists(audio_path):
        print(f"[!] 오류: 파일을 찾을 수 없습니다: {audio_path}")
        return None

    model = whisper.load_model(model_size)

    result = model.transcribe(
        audio_path,
        language=language,
        verbose=True
    )

    return result

def main():

    DEFAULT_AUDIO_FILE = "test3.m4a"
    DEFAULT_MODEL_SIZE = "large"      # tiny < base < small < medium < large (정확도 순)
    DEFAULT_LANGUAGE = "ko"

    if len(sys.argv) > 1:
        audio_file = sys.argv[1]
    else:
        audio_file = DEFAULT_AUDIO_FILE

    model_size = DEFAULT_MODEL_SIZE

    language = DEFAULT_LANGUAGE

    result = transcribe_audio(audio_file, model_size, language)

    if result:
        # 전체 텍스트 파일로 저장
        output_file = Path(audio_file).stem + "_transcription.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result["text"])
        print(f"\n[저장] 전체 텍스트가 저장되었습니다: {output_file}")

        # 세그먼트별 텍스트 파일로 저장
        segment_file = Path(audio_file).stem + "_segments.txt"
        with open(segment_file, "w", encoding="utf-8") as f:
            for i, segment in enumerate(result["segments"], 1):
                start = segment["start"]
                end = segment["end"]
                text = segment["text"]
                f.write(f"{i}. [{start:.2f}s - {end:.2f}s] {text}\n")
        print(f"[저장] 세그먼트별 텍스트가 저장되었습니다: {segment_file}")

    else:
        print("\n[!] 변환 실패")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] 사용자가 중단했습니다.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] 오류 발생: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)