# Windows 11 本机直接运行 macOS 软件环境（WSL2 嵌套 KVM + QEMU + WSLg）

本目录已在本机（`Intel Core i7-10700` Comet Lake 8 核 16 线程、`32 GB` 内存、Windows 11 24H2 Build `26200`）**零管理员弹窗、不关闭 Hyper-V、不破坏 Android 模拟器**的前提下，部署好硬件虚拟化加速（`kvm_intel` + `Hyper-V Enlightened VMCS`）的 **macOS Sequoia 15.4.1 (`Darwin 24.4.0 x86_64`)** 虚拟机。

## 一、一键启动方式

1. **断网隔离模式（默认，专用于运行未知/恶意 macOS `.dmg` / `.app` 样本）**：
   双击或命令行执行：
   ```bat
   c:\my_huawei\端安全检测智能体\诱骗类调研wiki\tools\macos_vm_on_windows\start_macos_gui.bat
   ```
   - 通过 `WSLg` 直接在 Windows 11 桌面弹出原生 macOS 图形窗口（同时在 `127.0.0.1:5900` 监听本地 VNC）。
   - 在 OpenCore 启动菜单按方向键 `→` 选择 **`macOS Base System`**（或已完成安装的磁盘卷）按回车即可进入系统。

2. **联网安装完整桌面系统模式（用于执行 `Reinstall macOS Sequoia`）**：
   ```bat
   c:\my_huawei\端安全检测智能体\诱骗类调研wiki\tools\macos_vm_on_windows\start_macos_gui.bat --online
   ```

## 二、本机实测运行证据（同目录 `proof_screenshots/`）

1. `01_opencore_boot_picker.png`：OpenCore UEFI 硬件加速引导界面；
2. `02_macos_sequoia_recovery_gui.png`：成功进入 `macOS Sequoia` 原生 Aqua 图形界面；
3. `03_macos_15_4_1_terminal_sw_vers.png`：`Terminal.app` 实测输出 `macOS 15.4.1 (24E263) / Darwin 24.4.0 x86_64`；
4. `04_live_dmg_cocoa_app_running.png`：断网态下通过 `hdiutil attach` 挂载真实 `.dmg` 安装包并在 `macOS 15.4.1` 内原生启动 Cocoa `.app` 图形窗口（`UNetbootin.app`）及触发恶意样本 `1f2fbb8b` 的 Mach-O 循环调用。

## 三、两种运行模式与当前 `C:\` 磁盘空间说明

| 模式 | 磁盘占用 | 当前状态 | 支持直接运行的 macOS 软件范围 |
| :--- | :--- | :--- | :--- |
| **轻量 BaseSystem 模式** | `~3.5 GB` | **已就绪，立即可用** | `x86_64` / `Universal` 原生 Cocoa (`AppKit`) `.app` 图形程序、`hdiutil` `.dmg` 挂载、Mach-O 命令行程序 |
| **完整 macOS 桌面模式** | `~38–45 GB` | 待腾出 `C:\` 空间或挂载外置盘后点击 `Reinstall macOS Sequoia` | 完整 `Finder.app`、`/usr/bin/osascript`（AppleScript 伪造密码框）、`System Settings`（TCC 隐私与辅助功能弹窗）、`CSIdentity`、`.pkg` 安装器 |

- **当前本机磁盘瓶颈提示**：`C:\`（总计 `1 TB`）当前仅剩 **`~7.9 GB`** 可用空间（在未获授权前未删除任何现有业务文件）。本机可评估清理或迁移至外置盘的大目录包括：
  - `C:\Users\admin\.android\avd`（`41.93 GB`，含 `fart_avd.avd` `20.14 GB`、`a11y_gui_avd.avd` `11.80 GB`、`jiagu_avd.avd` `9.99 GB`）
  - `C:\my_tools\codex-web*`（`24.48 GB`）
  - `C:\Users\admin\.cache\huggingface`（`12.78 GB`）
  - `C:\Users\admin\AppData\Local\Temp`（`3.11 GB`）
  - 或将 `start_macos_gui.bat` 中的 `mac_hdd_ng.img` 指向外接移动固态硬盘（如 `/mnt/d/mac_hdd_ng.img`）。
- **指令集架构边界**：本机 `i7-10700` 与 Apple `iMac20,1` 同代，可原生满速运行所有 **`x86_64`** 与 **`Universal (Fat Mach-O)`** 软件及所有 **`osascript` / `.dmg` / `.pkg`** 脚本载荷；仅含纯 `arm64` 单架构切片（无 `x86_64` 切片）的 Apple Silicon 专属二进制需提取其内置 `osascript` 脚本在虚拟机内复现弹窗，或使用 Apple M 系列硬件运行。
