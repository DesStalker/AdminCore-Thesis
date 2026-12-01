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
        $pages = [int]$doc.ComputeStatistics(2)
        foreach ($f in $doc.Fields) {
            if ($f.Type -eq 26) { [void]$f.Update() }
        }
        $doc.Save()
        $doc.ExportAsFixedFormat([IO.Path]::GetFullPath($Pdf),17,$false,0,0,1,1,0,$false,$true,1,$true,$true,$false)
        Write-Output ('Pages {0}; TOCs {1}' -f $doc.ComputeStatistics(2),$doc.TablesOfContents.Count)
    } finally { $doc.Close(0) }
} finally { $word.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($word) }

# Word can keep the original NUMPAGES cache in the saved XML even when PDF export
# displays the updated page count. Refresh only the cached results of these fields.
Add-Type -AssemblyName System.IO.Compression.FileSystem
$zip=[IO.Compression.ZipFile]::Open($path,[IO.Compression.ZipArchiveMode]::Update)
try {
    $entry=$zip.GetEntry('word/document.xml')
    $xml=New-Object Xml.XmlDocument
    $xml.PreserveWhitespace=$true
    $stream=$entry.Open()
    try { $xml.Load($stream) } finally { $stream.Close() }
    $ns=New-Object Xml.XmlNamespaceManager($xml.NameTable)
    $ns.AddNamespace('w','http://schemas.openxmlformats.org/wordprocessingml/2006/main')
    $changed=$false
    foreach ($field in $xml.SelectNodes('//w:instrText[normalize-space(.)="NUMPAGES"]',$ns)) {
        $result=$field.SelectSingleNode('following::w:fldChar[@w:fldCharType="separate"][1]/following::w:t[1]',$ns)
        if (-not $result) { throw 'Missing NUMPAGES result' }
        if ($result.InnerText -ne [string]$pages) {
            $result.InnerText=[string]$pages
            $changed=$true
        }
    }
    if ($changed) {
        $stream=$entry.Open()
        try { $stream.SetLength(0); $xml.Save($stream) } finally { $stream.Close() }
    }
} finally { $zip.Dispose() }
