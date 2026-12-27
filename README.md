# SC2 Discord Presence

Shows **"Starcraft 2"** in Discord instead of the auto-detected **"Starcraft 2: Battle Chest"**.

How it works: a small Python script starts at logon and waits in the background. When it sees `SC2_x64.exe` running, it sets a Rich Presence activity using a Discord developer application, which is named "Starcraft 2". When SC2 closes, it clears the activity.

## About the Discord application

The script uses a Discord developer application I created named "Starcraft 2", and the name you see in Discord comes from that application. If you'd rather not depend on it, create your own application at https://discord.com/developers/applications, give it the name you want shown, and replace the `CLIENT_ID` value in `sc2_presence.py` with your application's ID. You don't need its Client Secret or Public Key.

## 1. Prerequisites

- The **Discord desktop app** installed and signed in. Rich Presence doesn't work with Discord in a browser.
- **StarCraft II** installed through Battle.net.

## 2. Install Python and the two packages

In PowerShell:

```powershell
winget install -e --id Python.Python.3.13
```

**Close and reopen PowerShell**, then:

```powershell
py -m pip install pypresence psutil
```

> If typing `python` opens the Microsoft Store, turn off the placeholders: Settings → Apps → Advanced app settings → App execution aliases → switch off **python.exe** and **python3.exe**. The `py` launcher works either way.

## 3. Download `sc2_presence.py`

Pick a location you won't delete or move later, for example `C:\Users\<username>\`. The task in the next step runs the file from there.

## 4. Register the logon task

**Important:** Replace `C:\REPLACE\THIS\PATH\sc2_presence.py` below with the full path of where you placed the file. Keep the quotes around it exactly as they are.
Run the following in PowerShell.

```powershell
$pyw = "$env:LOCALAPPDATA\Programs\Python\Launcher\pyw.exe"
if (-not (Test-Path $pyw)) { $pyw = "C:\Windows\pyw.exe" }

$action = New-ScheduledTaskAction -Execute $pyw -Argument '"C:\REPLACE\THIS\PATH\sc2_presence.py"'
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit 0 -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "SC2 Discord Presence" -Action $action -Trigger $trigger -Settings $settings
```

The script ends automatically when you log off of Windows and starts again at the next logon.

## 5. Start

Run this in PowerShell to start the task immediately. You can also start it by logging out and back in to Windows.

```powershell
Start-ScheduledTask -TaskName "SC2 Discord Presence"
```

Start Starcraft 2. Within a few seconds, your Discord profile should show **Starcraft 2**.

## Troubleshooting

1. Check the script is running. In PowerShell:
   ```powershell
   Get-Process pythonw
   ```
   If this shows an error instead of a process, the script isn't running. Redo steps 4 and 5, making sure the path you entered on the line for `$action` in step 4 is the correct folder.
2. If the script is running, check that you are sharing your activity in Discord, and your status isn't set to Invisible.

## Uninstalling

To remove, run this in PowerShell, then delete `sc2_presence.py`:

```powershell
Unregister-ScheduledTask -TaskName "SC2 Discord Presence" -Confirm:$false
```

Then log out and back in, or open Task Manager (Ctrl + Shift + Esc), click "More details", in the bottom left corner, and end the task `pythonw.exe`.
