# Whisper 음성-텍스트 변환 테스트

## ✅ 완료된 작업
- [x] openai-whisper 패키지 설치
- [x] 테스트 스크립트 작성 (test_whisper.py)

## ⚠️ 필수 설치 항목

### FFmpeg 설치 필요
Whisper가 음성 파일을 처리하려면 FFmpeg가 필요합니다.

**Windows 설치 방법:**

1. **Chocolatey 사용 (권장)**
   ```powershell
   choco install ffmpeg
   ```

2. **수동 설치**
   - https://www.gyan.dev/ffmpeg/builds/ 접속
   - "ffmpeg-release-essentials.zip" 다운로드
   - 압축 해제 후 bin 폴더를 PATH에 추가

3. **설치 확인**
   ```bash
   ffmpeg -version
   ```

## 🚀 사용 방법

### 기본 실행
```bash
python test_whisper.py
```
실행 후 음성 파일 경로를 입력하면 됩니다.

### 파일 경로 직접 지정
```bash
python test_whisper.py "C:\path\to\your\audio.mp3"
```

### 지원 파일 형식
- MP3
- WAV
- M4A
- FLAC
- OGG
- 기타 FFmpeg가 지원하는 모든 형식

## 🤖 모델 크기 선택

| 모델 | 속도 | 정확도 | 크기 | 권장 용도 |
|------|------|--------|------|-----------|
| tiny | 매우 빠름 | 낮음 | ~1GB | 빠른 테스트 |
| base | 빠름 | 보통 | ~1GB | **일반 사용 권장** |
| small | 보통 | 좋음 | ~2GB | 정확도 중요시 |
| medium | 느림 | 높음 | ~5GB | 전문적 사용 |
| large | 매우 느림 | 최고 | ~10GB | 최고 품질 필요시 |

## 📝 출력 결과
- `[파일명]_segments.txt` 파일로 자동 저장
- `[파일명]_transcription.txt` 파일로 자동 저장
- 세그먼트별 타임스탬프 확인 가능

## 🌍 지원 언어
- `ko`: 한국어 (기본값)
- `en`: 영어
- `ja`: 일본어
- 기타 100개 이상 언어 지원

## 💡 팁
- 첫 실행시 모델 다운로드로 시간이 걸립니다
- GPU가 있으면 자동으로 사용되어 더 빠릅니다
- 긴 오디오는 base 모델로도 충분히 정확합니다