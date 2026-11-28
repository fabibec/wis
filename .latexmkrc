# .latexmkrc - Latexmk configuration

$pdf_mode  = 1;
$pdflatex = 'pdflatex --shell-escape %O %S';

# Biber instead of BibTeX
$biber = 'biber %O --output-safechars %B';
$bibtex_use = 2;            # Use Biber

# All files → build/
$out_dir = 'build';
$aux_dir = 'build';

# Additional cleanup files
push @generated_exts, 'ist';

'# Zed Editor Config
$silent = 1; # hides output from individual compiler passes
END { # only filter through log file at the end
    local $?;
    if (-s "$log_name") {
        Run_subst("texlogfilter $log_name | ansi2txt")
        # needs ansi2txt utility to remove colouring not displayed correctly in LSP log window in Zed
    }
}
'
