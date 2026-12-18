<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-online-course-cohort-launcher.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-online-course-cohort-launcher'
)

$ErrorActionPreference = 'Stop'
$SkillId = '492'
$SkillSlug = 'pro-online-course-cohort-launcher'
$RepoUrl = 'https://github.com/vbc-official/pro-online-course-cohort-launcher.git'

$RequiredInputs = @(
    @{ Field = 'Target Student & Transformation'; Detail = 'Who the course is for, starting skill level, and measurable end-state after completion.' },
    @{ Field = 'Course Format & Duration'; Detail = 'Length (e.g., 2-week sprint, 4-week cohort), live call cadence, and target ticket price.' },
    @{ Field = 'Existing Audience & Channels'; Detail = 'Email list size, social following, or B2B/community distribution channels.' },
    @{ Field = 'Delivery Stack'; Detail = 'Tools available (Zoom, Circle/Discord/Slack, Notion, Maven/Teachable, Stripe/Gumroad).' }
)
$Checklist = @(
    'Course positioning statement and backward-designed 4-week syllabus.',
    'High-converting landing page wireframe and beta pricing structure.',
    '14-day launch email/content sequence outline.',
    'Cohort onboarding, live session run-of-show, and testimonial capture templates.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing, Validating, and Launching Cohort-Based Online Courses'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
