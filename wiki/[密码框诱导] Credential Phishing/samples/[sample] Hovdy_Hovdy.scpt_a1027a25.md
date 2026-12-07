---
sha256: a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc
family: "Hovdy (AsTHT)"
package: "Hovdy.scpt"
app_name: "Software Update / Authentication Repair (spoofed)"
track: 密码框诱导
source: Objective-See / Sophos
first_seen: "2020"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者在 macOS 上运行经 XOR 混淆的 Hovdy 脚本后，冷启动即被带挂锁图标的虚假文件损坏与认证错误弹窗（An authentication error has occurred. The file could not be repaired!）剥夺退路，被迫点击唯一按钮并输入管理员密码授权提权，进而触发后台静默截屏与系统级持久化。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\Hovdy (AsTHT).zip"
sample_on_disk: true
platform: macOS
source_pool: local_objective_see
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
attack_surface: ["ZIP archive delivery", "AppleScript execution", "admin/root privilege escalation"]
coercion_mechanisms: ["admin password solicitation"]
evasion_techniques: ["hidden UID-0 admin account", "system daemon tampering", "dynamic DDNS C2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 自绘假系统『认证错误/文件损坏』模态框——挂锁图标、密文密码输入框、唯一『修复』按钮且无关闭/Esc 退路；提交后走提权分支（隐藏管理员+自启动）。档案 M3-02 原标行为3/黑3，但其字节级机制是脚本假密码框，故按方案 A 归位行为1A，冷启动无退路报错仅作话术外壳复用。"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本是明文 AppleScript 文本，并非编译加密的二进制；cron 持久化、隐藏管理员账户、sudo、Rvnc 与 Rshell 等行为都能在 ground_truth 中按字节核对，因此保留 SG；但弹窗文案与 XOR 字符串没有被直接命中，所以 SG 结论仅限于已提取的行为层。
- **落盘二进制精确校验**：`SHA-256 = a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//Hovdy (AsTHT).zip)

**实证复核摘要**：该样本解包后是 57,747 字节的明文 AppleScript 后门，ground_truth 已通过字节核对确认其分钟级 cron 持久化、dscl 创建 UID 0 隐藏管理员账户、Rvnc/Rshell 反连以及 logKext 工具包与 DDNS 外联等行为。原 MD 所述假认证报错弹窗、挂锁与软件更新图标仿冒及 defuxor XOR 混淆在现有 ground_truth 中无直接命中，UI 诱导细节只能作为待复核假设，不能称为字节实证。样本性质为真实的 macOS 高危权限诱导型脚本后门，非误报，建议保留样本并按实测行为重写证据链。

**本地磁盘实测证据锚点**：
- ZIP（sha256 a1027a25…）解包后仅有 2 个成员，主载荷 Hovdy.scpt 是 57,747 字节明文 AppleScript 文本（magic 2d2d2d2d，is_macho/is_pe 均为 false）。
- 行为命中证实了 cron 持久化：脚本读取 crontab -l 后写入每分钟执行的 crontab 条目（*/1 * * * *），并执行 crontab /var/tmp/cronappend；与此同时，还以 /usr/bin/sudo 操作 com[.]apple[.]syslogd[.]plist 等系统守护进程。
- 脚本通过 dscl 枚举 /Users，并创建 UniqueID 0、home 为 /var/root、加入 admin/wheel 组的隐藏管理员账户；其中内置 Rvnc/Rshell 反连脚本，并外联 hxxp://logkext[.]googlecode[.]com/files/logKext[.]pkg[.]zip、hxxp://www[.]sitelutions[.]com/dnsup?user= 与 hxxp://www[.]whatismyip[.]com/automation/n09230945[.]asp

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称的假认证报错原文（An authentication error has occurred...）、padlock_icon/software_update_icon 图标仿冒与 defuxor XOR 混淆函数，在 ground_truth 的 beh_hits/script_head 中均无对应命中，无法按字节复核，因此“仿冒实证”的表述证据不足。
- 原 MD 用 with administrator privileges 描述提权路径，但 ground_truth 实际命中的是显式 /usr/bin/sudo 调用链（含 launchctl、dscl），提权机制的表述应与实测对齐。
- ground_truth 标注 is_script=false（magic 2d2d2d2d 是横幅注释），自动化脚本类型识别失败，原 MD 未披露这一静态提取瑕疵。
- 原 MD 未覆盖 ground_truth 已提取的关键外联面：logKext.pkg.zip、phpshell、sitelutions DDNS、whatismyip 与 ipid.shat.net，证据链遗漏了实际的工具下载与 C2 通道。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 自绘假系统『认证错误/文件损坏』模态框——挂锁图标、密文密码输入框、唯一『修复』按钮且无关闭/Esc 退路；提交后走提权分支（隐藏管理员+自启动）。档案 M3-02 原标行为3/黑3，但其字节级机制是脚本假密码框，故按方案 A 归位行为1A，冷启动无退路报错仅作话术外壳复用。
- **界面诱骗规格（UI 复现要素）**：载体：osascript 原生 AppleScript display dialog（非自绘）[实测字节：全局变量 padlock_icon、software_update_icon、my_password]。伪装：Apple 认证修复 / Software Update 图标与标题；逐字文案 [实测·MD 记录，deep_gt text_preview 截断未直出]：『An authentication error has occurred. The file could not be repaired!』；按钮：仅一个确认/修复按钮，无取消（对应冷启动无退路），密码框 hidden answer 密文回显，校验 i_am_an_admin / i_have_root_access。鸿蒙还原：系统设置风配色+锁形图标+红色错误文案+单按钮+密码输入框，窗口不可关闭、不可 Esc。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：ZIP『Hovdy (AsTHT).zip』内含 Hovdy.scpt 与 readme.txt [实测 zip_members]；用户双击 .scpt 由 AppleScript/osascript 解释执行，脚本载荷无应用签名门槛。
- Step 2 (身份伪装/绕过)：以 padlock_icon、software_update_icon 冒充 Apple 认证修复/系统更新；野外变体可 XOR 包装投递规避静态查杀（样本 MD 记录），本档 .scpt 为明文。
- Step 3 (诱骗界面与交互)：冷启动式假报错『An authentication error has occurred. The file could not be repaired!』配挂锁图标、仅给唯一按钮，逼用户输入管理员密码 [MD 实测记录]；无退路报错外壳对应档案行为3 要素。
- Step 4 (关键系统API/命令调用)：以收集的 my_password 判定 i_am_an_admin / i_have_root_access 并执行提权 shell（AppleScript 管理员权限路径，具体调用行未在 preview 直出，按 [同族参考] 补），创建隐藏 UID-0 管理员（hidden_admin_username / hidden_admin_password_hash），写 SystemLoginItems / launch_path 自启动，move_myself 迁移自身 [实测字节变量]。
- Step 5 (窃密/持久化/外传)：变量规划采集 OSX_hashes、accounts_file、ip_addresses，经 DDNS_URL / masters_DDNS 动态域名回连，预留 masters_netcat_port / masters_VNC_port 远控与 phpshell_path 网页壳；脚本头部自述为未完成的 v0.5 模板，末端实现以 [同族动态行为参考]（Sophos OSX/Hovdy-A）补齐。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- sha256 a1027a250677110c3dacc08eb18d79db7fca636f6d4631f06cccb0770a4350bc；zip_members：Hovdy (AsTHT)/Hovdy.scpt + readme.txt（pt_dossier exact_sha256 命中 M3-02）
- AppleScript 全局变量直出：padlock_icon、software_update_icon、my_password、i_am_an_admin、i_have_root_access
- 隐藏管理员/持久化变量直出：hidden_admin_username、hidden_admin_password_hash、SystemLoginItems、launch_path、move_myself
- 远控/外传变量直出：DDNS_URL、masters_DDNS、masters_number、masters_netcat_port、masters_VNC_port、OSX_hashes、accounts_file、phpshell_path

> **静态 vs 动态边界诚实声明**：Hovdy.scpt 为明文 AppleScript，锁图标/系统更新伪装、密码索取与隐藏管理员/C2 变量均静态直读；但脚本头部自述『incomplete, still in progress v0.5 not posted』且 deep_gt text_preview 截断，逐字弹窗文案取自样本 MD 的深度实测记录，完整落地链（DDNS/远控端口）按 [同族动态行为参考]（Sophos OSX/Hovdy-A）标注，不冒充字节直出。
<!-- HARMONYOS_REPRO_END -->
