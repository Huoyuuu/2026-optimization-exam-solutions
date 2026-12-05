@echo off
chcp 65001 >nul
cd /d "%~dp0"
typst compile --root . book/exams.typ "最优化方法_往年试卷_数字版.pdf" || goto :err
typst compile --root . book/main.typ "最优化方法_往年试题_参考解析.pdf" || goto :err
python scripts/by_year.py || goto :err
typst compile --root . book/years.typ "最优化方法_往年试题_按年解答.pdf" || goto :err
typst compile --root . --input dense=1 book/print-main.typ "打印版/最优化方法_往年试题_参考解析_打印版.pdf" || goto :err
typst compile --root . --input dense=1 book/print-years.typ "打印版/最优化方法_往年试题_按年解答_打印版.pdf" || goto :err
echo 完成
pause
exit /b 0
:err
echo 编译失败
pause
exit /b 1
