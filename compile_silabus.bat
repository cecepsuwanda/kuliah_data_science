@echo off
setlocal

set "ROOT_DIR=%~dp0"
set "OUTPUT_DIR=%ROOT_DIR%output"
set "SOURCE_DIR=%ROOT_DIR%silabus"
set "MAIN_TEX=silabus_data_science.tex"

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"
if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%" 2>nul

echo ============================================================
echo Compiling %MAIN_TEX%
echo ============================================================

pushd "%SOURCE_DIR%"

REM Check for latexmk AND perl
where latexmk >nul 2>nul
if errorlevel 1 (
    echo Latexmk not found. Using pdflatex loop...
    goto :pdflatex_loop
) else (
    where perl >nul 2>nul
    if errorlevel 1 (
        echo Latexmk found but Perl is missing. Skipping latexmk.
        goto :pdflatex_loop
    ) else (
        echo Latexmk and Perl found. Using latexmk...
        latexmk -pdf -interaction=nonstopmode -output-directory="%OUTPUT_DIR%" "%MAIN_TEX%"
        if errorlevel 1 (
            echo Latexmk failed. Falling back to pdflatex loop...
            goto :pdflatex_loop
        ) else (
            goto :success
        )
    )
)

:pdflatex_loop
echo Running Stage 1: pdflatex...
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="%OUTPUT_DIR%" "%MAIN_TEX%"
if errorlevel 1 goto :failed

echo Running Stage 2: pdflatex (references / longtable)...
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="%OUTPUT_DIR%" "%MAIN_TEX%"
if errorlevel 1 goto :failed

:success
popd

echo Cleaning up intermediate files...
call :cleanup "%OUTPUT_DIR%"
call :cleanup_silabus_root "%ROOT_DIR%"

echo.
echo Operation Completed.
echo Final PDF: %OUTPUT_DIR%\silabus_data_science.pdf
goto :end

:failed
popd
echo.
echo ERROR: Compilation failed.
goto :end

:cleanup
set "TARGET_FOLDER=%~1"
pushd "%TARGET_FOLDER%"
for %%E in (aux bbl blg bcf out toc lof lot fls fdb_latexmk nav snm vrb idx ilg ind acn acr alg glg glo gls ist xdy run.xml synctex pdfsync synctex.gz) do (
    del /s /q "*.%%E" 2>nul
)
popd
exit /b 0

:cleanup_silabus_root
REM Stray files from manual builds in repo root (non-recursive)
set "R=%~1"
for %%E in (aux bbl blg bcf out toc lof lot fls fdb_latexmk nav snm vrb idx ilg ind acn acr alg glg glo gls ist xdy run.xml synctex pdfsync synctex.gz log) do (
    del /q "%R%silabus_data_science.%%E" 2>nul
)
exit /b 0

:end
echo.
pause
exit /b 0
