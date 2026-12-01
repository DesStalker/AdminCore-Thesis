param([Parameter(Mandatory=$true)][string]$Docx, [string]$Pdf)
$ErrorActionPreference='Stop'
$path=(Resolve-Path -LiteralPath $Docx).Path
if (-not $Pdf) { $Pdf=[IO.Path]::ChangeExtension($path,'.pdf') }
$word=New-Object -ComObject Word.Application
$word.Visible=$false
$word.DisplayAlerts=0
try {
    $doc=$word.Documents.Open($path,$false,$false,$false)
    try {
        $null=$doc.Fields.Update()
        $doc.Repaginate()
        foreach ($toc in $doc.TablesOfContents) {
            $toc.Update()
            foreach ($p in $toc.Range.Paragraphs) {
                $p.Format.Alignment=0
                $p.Format.FirstLineIndent=0
                $p.Format.SpaceBefore=0
                $p.Format.SpaceAfter=2
            }
        }
        $doc.Repaginate()
        foreach ($toc in $doc.TablesOfContents) { $toc.UpdatePageNumbers() }
        $doc.Save()
        $doc.ExportAsFixedFormat([IO.Path]::GetFullPath($Pdf),17,$false,0,0,1,1,0,$false,$true,1,$true,$true,$false)
        Write-Output ('Pages {0}; TOCs {1}' -f $doc.ComputeStatistics(2),$doc.TablesOfContents.Count)
    } finally { $doc.Close(0) }
} finally { $word.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($word) }
