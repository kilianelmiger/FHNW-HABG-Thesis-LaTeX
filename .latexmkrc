# latexmk: pdfLaTeX mit biber. Hilfsdateien in build/, PDF neben main.tex.
$pdf_mode    = 1;
$aux_dir     = 'build';
$out_dir     = '.';
$emulate_aux = 1;
$pdflatex    = 'pdflatex -synctex=1 -interaction=nonstopmode %O %S';
@default_files = ('main.tex');
$clean_ext   = 'synctex.gz run.xml bbl bcf';
