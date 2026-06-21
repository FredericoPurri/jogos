# Conta linhas de código no diretório do Arcade Hub
# Uso:
#   .\contar-linhas.ps1
#   .\contar-linhas.ps1 -Diretorio "C:\fred\jogos\connect4-agente"

param(
    [string]$Diretorio = $PSScriptRoot
)

$Extensoes = @(".html", ".css", ".js", ".ts", ".py", ".json")
$Ignorar   = @(".git", "node_modules", "__pycache__", ".cursor")

$raiz = Resolve-Path $Diretorio -ErrorAction Stop

Write-Host ("=" * 56)
Write-Host "  Contador de Linhas - Arcade Hub"
Write-Host ("=" * 56)
Write-Host "  Diretorio: $raiz"
Write-Host "  Extensoes: $($Extensoes -join ', ')"
Write-Host ("-" * 56)

$arquivos = Get-ChildItem -Path $raiz -Recurse -File |
    Where-Object {
        $Extensoes -contains $_.Extension.ToLower() -and
        ($Ignorar | ForEach-Object { $_.FullName -notmatch [regex]::Escape($_) }) -notcontains $false
    } |
    Where-Object {
        $ok = $true
        foreach ($pasta in $Ignorar) {
            if ($_.FullName -like "*\$pasta\*") { $ok = $false; break }
        }
        $ok
    }

$resultados = foreach ($arq in $arquivos) {
    $linhas = Get-Content -Path $arq.FullName -Encoding UTF8 -ErrorAction SilentlyContinue
    if ($null -eq $linhas) { $linhas = @() }
    elseif ($linhas -is [string]) { $linhas = @($linhas) }

    $total     = $linhas.Count
    $naoVazias = ($linhas | Where-Object { $_.Trim() -ne "" }).Count
    $vazias    = $total - $naoVazias
    $rel       = $arq.FullName.Substring($raiz.Path.Length + 1)

    [PSCustomObject]@{
        Caminho    = $rel
        Ext        = $arq.Extension.ToLower()
        Total      = $total
        NaoVazias  = $naoVazias
        Vazias     = $vazias
    }
}

if ($resultados.Count -eq 0) {
    Write-Host "  Nenhum arquivo de codigo encontrado."
    exit 0
}

# Por extensao
Write-Host ""
Write-Host "  Por tipo de arquivo:"
$resultados | Group-Object Ext | Sort-Object Name | ForEach-Object {
    $qtd  = $_.Count
    $tot  = ($_.Group | Measure-Object -Property Total -Sum).Sum
    $nv   = ($_.Group | Measure-Object -Property NaoVazias -Sum).Sum
    Write-Host ("    {0,-6}  {1,3} arquivo(s)  ->  {2,7:N0} linhas ({3:N0} nao vazias)" -f $_.Name, $qtd, $tot, $nv)
}

# Top 10
Write-Host ""
Write-Host "  Maiores arquivos:"
$resultados | Sort-Object Total -Descending | Select-Object -First 10 | ForEach-Object -Begin { $i = 1 } -Process {
    Write-Host ("    {0,2}. {1,6:N0} linhas  {2}" -f $i, $_.Total, $_.Caminho)
    $i++
}

# Totais
$totArq = $resultados.Count
$totLin = ($resultados | Measure-Object -Property Total -Sum).Sum
$totNV  = ($resultados | Measure-Object -Property NaoVazias -Sum).Sum
$totVaz = ($resultados | Measure-Object -Property Vazias -Sum).Sum

Write-Host ""
Write-Host ("=" * 56)
Write-Host ("  Arquivos analisados : {0}" -f $totArq)
Write-Host ("  Linhas totais       : {0:N0}" -f $totLin)
Write-Host ("  Linhas nao vazias   : {0:N0}" -f $totNV)
Write-Host ("  Linhas em branco    : {0:N0}" -f $totVaz)
Write-Host ("=" * 56)