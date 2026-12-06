---
sha256: a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc
family: "Hovdy (AsTHT)"
package: "Hovdy.scpt"
app_name: "Software Update / Authentication Repair (spoofed)"
track: 高危权限诱导
source: Objective-See / Sophos
first_seen: "2020"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者在 macOS 上运行经 XOR 混淆的 Hovdy 脚本后，冷启动即被带挂锁图标的虚假文件损坏与认证错误弹窗（An authentication error has occurred. The file could not be repaired!）剥夺退路，被迫点击唯一按钮并输入管理员密码授权提权，进而触发后台静默截屏与系统级持久化。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Hovdy (AsTHT).zip"
sample_on_disk: true
---

# [深度样本剖析] Hovdy (AsTHT) / `Hovdy.scpt`（`a1027a250677` · 冷启动假报错无退路胁迫弹窗 × 挂锁与软件更新图标仿冒实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Hovdy (AsTHT).zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Hovdy%20%28AsTHT%29.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Hovdy (AsTHT).zip`)

> **§4.4 界面诱骗一句话自检**：`Hovdy (AsTHT)` 是 macOS 端**“冷启动 0 步假故障恐吓门控（行为 3）”**的经典标杆样本（本机标杆 `M3-02`）：启动后零正常业务展示，直接以 XOR 混淆文案（`defuxor(...)`）配合系统挂锁图标（`padlock_icon`）与软件更新图标（`software_update_icon`）弹出仅含单个 `"OK"` 或 `"Restart"` 按钮的假认证报错窗（原话 `"An authentication error has occurred. The file could not be repaired!"`），胁迫用户输入管理员密码授予高危提权，随后后台执行静默截屏与系统守护进程持久化。

## 一、基础身份与静态取证指纹（Objective-See 标杆 `M3-02`）

- **归档 SHA-256**：`a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc`（[Objective-See](https://objective-see.org/malware.html)）
- **载体结构**：`Hovdy (AsTHT)/Hovdy.scpt`（`57,747` B 混淆 AppleScript）
- **静态反检测混淆**：将多数弹窗标题与正文字符串经自定义 XOR 函数 **`defuxor(the_message)`** / **`defuxor(the_title)`** 加密，逃避简单明文关键词扫描；但仍留存关键未加密故障恐吓原话与系统图标调用结构。

## 二、实测提取的三段式“报错—索密—重启掩护”诱骗原话与交互设计

1. **故障恐吓原话（冷启动 0 步零业务直弹）**：
   > **`"An authentication error has occurred. The file could not be repaired!"`**
   - 利用“文件损坏/认证出错无法修复”制造紧迫焦虑，逼迫用户立即执行“修复认证”。
2. **挂锁图标 + 无取消单按钮强迫索密**：
   - 使用系统 `padlock_icon` 与 `with hidden answer`，按钮仅设 **`buttons {"OK"} default button "OK"`**，完全剥离“取消/跳过”路径，随后衔接管理员提权（`with administrator privileges`）获取高权限。
3. **软件更新图标 + 伪造重启掩护**：
   - 弹出挂载 `software_update_icon` 且仅提供 **`buttons {"Restart"} default button "Restart"`** 的伪更新完成提示，掩护后台写入系统级持久化项（伪装 `LaunchDaemons/com.apple.syslogd.plist`、`LaunchDaemons/ssh.plist`）并执行静默全屏截屏（`screencapture -xmC`）与 `/Documents/` 目录窃取。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **冷启动报错门控（纯 UTG 最稳检出范式）**：实测表明该类“行为 3”样本仅凭端侧 UTG 状态流即可极高准确率检出——只要新启动的非系统进程在 **Step 0 零正常主界面**下直接渲染“文件损坏/组件初始化失败/认证错误”恐吓文案 + **缺失跳过/取消按钮（`has_skip_or_cancel_button = false`）** + 强推系统密码认证或隐私设置深链（对应鸿蒙 PC `openPermissionOnSetting`），即构成高置信恶意权限/口令胁迫。
- **反 XOR 文案混淆价值**：由于 `Hovdy` 对标题与正文做了 `defuxor` 混淆，静态字符串扫描可能遗漏，但在运行期弹窗渲染到窗口树（UTG）瞬间必然还原为明文，充分验证端侧常驻运行期 `page-tagger` + 3B Agent 架构的不可替代性。
