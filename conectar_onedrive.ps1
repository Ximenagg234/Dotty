# Conecta las carpetas compartidas de OneDrive con el repositorio. No borra nada.
param([Parameter(Mandatory = $true)][string]$Compartidas)
$repo = $PSScriptRoot
$carpetas = '05-video\originales', '05-video\referencias', '05-video\terminados',
            'brand\inspiracion', 'brand\luma-estudio\muestras', 'brand\luma-estudio\fondos'
foreach ($c in $carpetas) {
    $origen = Join-Path $Compartidas (Split-Path $c -Leaf)
    $destino = Join-Path $repo $c
    if (-not (Test-Path -LiteralPath $origen)) { Write-Host "FALTA en OneDrive: $origen"; continue }
    if (Test-Path -LiteralPath $destino) {
        if ((Get-Item -LiteralPath $destino).LinkType) { Write-Host "Ya conectada: $c"; continue }
        Rename-Item -LiteralPath $destino -NewName ((Split-Path $c -Leaf) + '_antes') -ErrorAction Stop
    }
    New-Item -ItemType Junction -Path $destino -Target $origen | Out-Null
    Write-Host "Conectada: $c"
}
