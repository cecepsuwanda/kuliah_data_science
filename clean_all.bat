@echo off
setlocal

set "ROOT=%~dp0"
pushd "%ROOT%"

echo ============================================================
echo Membersihkan seluruh codebase dari file bantu LaTeX
echo ============================================================
echo.
echo Root: %ROOT%
echo.

REM Hapus semua file bantu LaTeX secara rekursif di seluruh folder
for %%E in (
    aux
    log
    out
    toc
    lof
    lot
    lol
    bbl
    blg
    bcf
    fls
    fdb_latexmk
    synctex
    synctex.gz
    run.xml
    nav
    snm
    vrb
    idx
    ilg
    ind
    acn
    acr
    alg
    glg
    glo
    gls
    ist
    xdy
    pdfsync
    pdf
) do (
    del /s /q "*.%%E" 2>nul
)

REM Hapus isi folder output (hasil kompilasi)
if exist "output\" (
    echo Membersihkan folder output...
    del /s /q "output\*.*" 2>nul
    for /d %%D in ("output\*") do rmdir "%%D" 2>nul
)

popd

echo.
echo ============================================================
echo Pembersihan selesai. Seluruh codebase bersih dari file bantu LaTeX.
echo ============================================================
echo.
pause
exit /b 0
