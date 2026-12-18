$docxPath = (Resolve-Path ".\MedIntel_AI_Project_Report_Nareshkumar_M.docx").Path
$pdfPath = [System.IO.Path]::ChangeExtension($docxPath, "pdf")

Write-Host "Converting: $docxPath to $pdfPath"

$word = $null
$doc = $null

try {
    # Terminate any hung Word instances
    Get-Process -Name "WINWORD" -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
    Start-Sleep -Milliseconds 500

    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0 # wdAlertsNone

    $doc = $word.Documents.Open($docxPath, $false, $true) # Open ReadOnly

    # Update fields (e.g. page numbers)
    try { $doc.Fields.Update() } catch {}

    # Export to PDF (17 = wdExportFormatPDF)
    $doc.ExportAsFixedFormat($pdfPath, 17)
    Start-Sleep -Seconds 2

    $pageCount = $doc.ComputeStatistics(2) # 2 = wdStatisticPages
    Write-Host "Total Pages in Word: $pageCount"

    $doc.Close(0)
    $doc = $null
    $word.Quit(0)
    $word = $null

    Write-Host "PDF Export Succeeded!"
}
catch {
    Write-Error "Error converting to PDF: $_"
}
finally {
    if ($doc -ne $null) {
        try { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null } catch {}
    }
    if ($word -ne $null) {
        try { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null } catch {}
    }
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
}
