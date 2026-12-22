# latexmk: pdfLaTeX mit biber. Hilfsdateien in build/, PDF neben main.tex.
$pdf_mode    = 1;
$aux_dir     = 'build';
$out_dir     = '.';
$emulate_aux = 1;
$pdflatex    = 'internal pdflatex_smallimages pdflatex -synctex=1 -interaction=nonstopmode %O %S';
@default_files = ('main.tex');
$clean_ext   = 'synctex.gz run.xml bbl bcf';

# Schalter smallimages in main.tex: nach jedem erfolgreichen pdfLaTeX-Lauf grosse Bilder
# verkleinern, siehe tools/bilder_verkleinern.py. Steht der Schalter auf false, läuft kein Python.
# Fehlen Python oder Pillow, läuft alles normal weiter, es entstehen nur keine neuen Kopien.
sub pdflatex_smallimages {
    my $ret = system(@_);
    return $ret if $ret != 0;          # Fehler: Status sofort zurückgeben, nichts bereinigen
    my $log = "$aux_dir/$root_filename.log";
    open(my $fh, '<', $log) or return $ret;
    my $on = grep { /^smallimages: on/ } <$fh>;
    close($fh);
    return $ret unless $on;
    my $changed = 0;
    if (open(my $py, '-|', 'python3', 'tools/bilder_verkleinern.py', "$aux_dir/$root_filename.smallimages")) {
        while (<$py>) { print; $changed = 1 if /^smallimages: Kopien/; }
        close($py);
    } else {
        print "smallimages: python3 nicht gefunden, es entstehen keine neuen Kopien.\n";
    }
    # Neue Kopien oder Stempel: genau ein weiterer Durchgang, damit sie im PDF stehen.
    $ret = system(@_) if $changed;
    return $ret;
}
