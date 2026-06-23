@echo off
chcp 65001 >nul
setlocal EnableDelayedExpansion
cd /d "%~dp0"

set /p WEEK="주차 번호를 입력하세요 (예: 13): "

if "!WEEK!"=="" (
    echo [오류] 주차 번호가 입력되지 않았습니다.
    pause
    exit /b 1
)

for /f "delims=0123456789" %%a in ("!WEEK!") do (
    echo [오류] 숫자만 입력하세요. 입력값: !WEEK!
    pause
    exit /b 1
)

set "TARGET=!WEEK!주차"
echo.
echo === !TARGET! 폴더 구조 생성 ===

if not exist "!TARGET!" (
    mkdir "!TARGET!"
    echo [생성] !TARGET!\
) else (
    echo [존재] !TARGET!\ ^(건너뜀^)
)

for %%D in (lecture_video worksheet lecture_notes lecture_stt) do (
    if not exist "!TARGET!\%%D" (
        mkdir "!TARGET!\%%D"
        echo [생성] !TARGET!\%%D\
    ) else (
        echo [존재] !TARGET!\%%D\ ^(건너뜀^)
    )
)

echo.
echo 완료.
pause
endlocal
