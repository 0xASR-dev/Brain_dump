# C: Drive Cleanup Plan — laptop-11buonko (user: asus)

Scanned 4 Nov 2026. Nothing was deleted or moved. Sizes are exact for individual files. Folder totals (caches, Recycle Bin) were not measured. The disk-usage tool on your PC wasn't ready, so get exact folder sizes from **WizTree**, which you already have installed (Start → WizTree → scan C:).

Legend: ✅ safe to delete · 📦 move to D: · ⚠️ check before deleting · ⛔ do not touch

---

## 1. The biggest single win: WSL Linux disk (4.68 GB) 📦

`C:\Users\asus\AppData\Local\wsl\{e0adb644…}\ext4.vhdx` is **4.68 GB**. This file is your whole WSL Linux install, so **don't delete it by hand**. Move it to D: the supported way. Run these in PowerShell:

```powershell
wsl --list --verbose                 # note the distro name, e.g. Ubuntu
wsl --shutdown
wsl --manage Ubuntu --move D:\WSL\Ubuntu
```

(`--manage --move` needs WSL 2.3 or later. Run `wsl --update` first if it isn't recognised.) WSL keeps working exactly as before.

If you no longer use WSL at all, `wsl --unregister Ubuntu` deletes it and frees the 4.68 GB. **All Linux files are lost**, so back them up first.

---

## 2. Safe to delete — system junk ✅

| What | Where | How |
|---|---|---|
| Recycle Bin (**~14,900 items**) | `C:\$Recycle.Bin` | Right-click Recycle Bin → Empty |
| Windows Update leftovers, temp files, old logs, thumbnails | `C:\Windows\SoftwareDistribution\Download`, `C:\Windows\Temp`, etc. | Start → **Disk Cleanup** → *Clean up system files* → tick everything **except "Downloads"** → OK |
| Old component versions (WinSxS) | `C:\Windows\WinSxS` | Admin PowerShell: `DISM /Online /Cleanup-Image /StartComponentCleanup` — **never delete WinSxS by hand** |
| Windows power-diagnostics trace | `AppData\Local\Temp\energy-trace.etl` (28.6 MB) + `battery-report.xml`, `energy-report.xml` | Delete |
| 2007 VC++ installer debris in C:\ root | `C:\install.exe`, `install.ini`, `install.res.*.dll`, `eula.*.txt`, `globdata.ini`, `VC_RED.cab`, `VC_RED.MSI`, `vcredist.bmp` | Delete (~3 MB; a known VC++ 2008 bug left these in the root) |

Optional: **hibernation file** `C:\hiberfil.sys` (usually 40–75% of your RAM). Admin PowerShell: `powercfg /h off`. You lose Hibernate and Fast Startup. Boot may get a few seconds slower. Nothing else breaks.

---

## 3. Safe to delete — developer caches ✅
All of these are re-downloaded automatically when needed. Your projects and installed tools won't break.

| Cache | Command (run in terminal) |
|---|---|
| npm cache `AppData\Local\npm-cache` | `npm cache clean --force` |
| pnpm store `AppData\Local\pnpm\store` | `pnpm store prune` |
| pip cache `AppData\Local\pip` | `pip cache purge` |
| Old Playwright browsers (you have **two versions** of each) | Delete `chromium-1234`, `chromium_headless_shell-1234`, `ffmpeg-1011` in `AppData\Local\ms-playwright` (keep the -1248/-1013 ones) |
| Gradle daemons/logs `C:\Users\asus\.gradle\daemon` | Delete the folder |
| AI-tool caches in `C:\Users\asus\.cache` (`codex-runtimes`, `opencode`, `kilo`, `hyperframes`, `chrome-devtools-mcp`) | Delete contents; tools rebuild them |
| `AppData\Local\Temp` | Already nearly empty. Disk Cleanup handles it. |

---

## 4. Your own files — big ones I found
### 4a. Installers you already ran — delete ✅ (~730 MB)
| File | Size |
|---|---|
| Downloads\Tellnova-1.2.2-win-x64.zip | 409 MB |
| Downloads\FreeBoomShare-latest.exe | 133 MB |
| Downloads\Concat-0.2.8-windows-x86_64-setup.exe (Concat is installed) | 87 MB |
| Downloads\Mechvibes.Setup.2.3.4.exe | 65 MB |
| Downloads\hwi64_854.exe (HWiNFO is installed) | 21 MB |
| C:\Users\asus\edb_npgsql.exe | 13 MB |
| Downloads\validrive.exe, WinMemoryCleaner.exe | <1 MB |

### 4b. Zip + already-extracted folder duplicates — delete the .zip ✅ (once you've confirmed the folder is complete)
`23f3001124.zip`, `SimpleEnglish-main.zip`, `sunwai.zip`, `sunwai-v2-docs.zip`, and `files (1).zip` (30 MB) all sit next to their extracted folders in Downloads.

### 4c. Likely duplicates ⚠️ (check, then keep one)
- `GuideSync_Project_Context_1.md / _2.md / _3.md` are all exactly 32,474 bytes
- `…Codec Technologies_noc.pdf` and `…noc (1).pdf` (same size)
- `316c377f…PL_Details.pdf` and `(1).pdf` (same size)
- `ApplicationForm.pdf`, `(1)`, `(2)`, `(3)`
- `Avneesh_Singh_Intro_30s_master.mp4` (111 MB) vs `avneesh-intro.mp4` (21 MB): keep the master, but move it to D:

### 4d. Large media/archives — move to D: 📦
| File | Size |
|---|---|
| Downloads\Free AI Hacking Course_ Indirect Prompt Injection.mp4 | 238 MB |
| Desktop\kiro_hack_pjt time tabl.zip | 171 MB |
| Videos\HOSPITAL MANAGEMENT SYSTEM.mp4 | 171 MB |
| Videos\Influencer engagement and sponsor coordination platform.mp4 | 139 MB |
| Downloads\Avneesh_Singh_Intro_30s_master.mp4 | 111 MB |
| Downloads\vecteezy_national-emblem…4k.mp4 | 62 MB |
| Desktop\project root.zip | 57 MB |
| Desktop\side_end_developer…mp4 | 49 MB |
| Documents\982e935f.mp4 | 34 MB |
| Downloads\DBMS_MAD1_ET_PYQ.pdf | 30 MB |
| Downloads\Untitled file.json (Lottie export) | 21 MB |

---

## 5. Move to D: permanently (so C: stays free) 📦

**User folders. Do this the proper way, not by cut-paste.** Right-click **Downloads** (and Desktop, Documents, Videos, Pictures) in File Explorer → Properties → **Location** tab → *Move…* → choose e.g. `D:\Users\Avneesh\Downloads` → Apply → Yes to moving files. Windows and all your apps follow the new location automatically.

**Developer caches.** Point them at D: so they never fill C: again:
```powershell
npm config set cache "D:\DevCache\npm"
pnpm config set store-dir "D:\DevCache\pnpm-store"
setx PIP_CACHE_DIR "D:\DevCache\pip"
setx PLAYWRIGHT_BROWSERS_PATH "D:\DevCache\ms-playwright"
setx OLLAMA_MODELS "D:\DevCache\ollama-models"   # your Ollama models folder is empty now; future models go to D:
```
Open a new terminal afterwards. You'll need to run `npx playwright install` once.

**Installed programs.** Don't move these by cut-paste, because that breaks them. Uninstall the app, then reinstall it with D:\ as the install path. Good candidates: CapCut, OBS, JetBrains IDEs, Wondershare, Android Studio, games (Xbox app → Settings → Install options → D:).

---

## 6. Unused apps — uninstall via Settings → Apps ⚠️
You have many overlapping AI IDEs/agents installed: **Antigravity + Antigravity IDE, Trae (+ .trae-cn), Cursor, VS Code, Warp, Qoder, Kiro, CodeBuddy, Cline, Continue, Roo, Augment, Zencoder, OpenHands, iFlow, Junie, Qwen, …**. Each one keeps its own extensions and cache (often 300 MB–1 GB+). Uninstall the ones you don't use through **Settings → Apps → Installed apps**. After that, delete the matching leftover dot-folder in `C:\Users\asus\` (e.g. `.trae-cn`, `.qoder`, `.codebuddy`).

Also check: Wondershare, Skylum, Aiseesoft, Lavasoft, Hotspot Shield TAP, TurboVPN, Respondus, WebEx, VMware, VirtualBox (your `VirtualBox VMs` folder is empty).

---

## 7. ⛔ Do NOT delete or move
- `C:\Windows` (incl. WinSxS, Installer, System32), `C:\Program Files`, `C:\Program Files (x86)` (use uninstall instead)
- `C:\ProgramData\Package Cache` (needed to repair or uninstall Visual C++/.NET/VS components)
- `C:\Recovery`, `C:\System Volume Information`, `C:\Config.Msi`, `C:\DRIVERS`, `C:\AMD`, `C:\eSupport` (ASUS recovery/drivers)
- `C:\swapfile.sys`, `C:\pagefile.sys`, `NTUSER.DAT*` files
- `AppData\Roaming` and `AppData\Local` as whole folders (only the specific caches above)
- `.ssh`, `.aws`, `.gitconfig`, `.claude*`, `.ollama\id_ed25519` (keys and configs)
- `C:\Users\asus\AppData\Local\wsl\…\ext4.vhdx` (move it with `wsl --manage`, never delete it by hand)

---

## Suggested order (biggest win, lowest risk first)
1. Empty Recycle Bin
2. Disk Cleanup → Clean up system files
3. Delete installers (section 4a) and duplicate zips (4b)
4. Run the cache-clean commands (section 3)
5. Move WSL to D: (section 1), which frees 4.68 GB
6. Relocate Downloads/Desktop/Videos/Documents to D: (section 5)
7. Uninstall unused IDEs/apps (section 6)
8. Optional: `powercfg /h off`

Aim to keep **at least 15–20% of C: free**. Windows slows down noticeably below roughly 10%.
