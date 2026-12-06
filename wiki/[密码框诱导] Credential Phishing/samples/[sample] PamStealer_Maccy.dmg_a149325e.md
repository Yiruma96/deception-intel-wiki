---
sha256: a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44
family: "PamStealer"
package: "Maccy.dmg / Maccy"
app_name: "Maccy (spoofed)"
track: 密码框诱导
source: Objective-See / Jamf Threat Labs
first_seen: "2026-07"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者从高仿网站下载伪装为知名 macOS 剪贴板工具 Maccy 的恶意 DMG 并按引导放行后，进程内直接用原生 NSAlert 渲染假系统认证密码框，并调用 libpam（pam_authenticate）在进程内校验开机密码真伪，彻底绕过 osascript 与 dscl 子进程监控。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\PamStealer.zip"
sample_on_disk: true
---

# [深度样本剖析] PamStealer / `Maccy.dmg`（`a149325ec777` · 原生 `NSAlert` × `libpam` 无子进程口令校验实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[PamStealer.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/PamStealer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PamStealer.zip`)

> **§4.4 界面诱骗一句话自检**：受害者误入仿冒开源剪贴板工具 `Maccy` 的钓鱼下载站并安装恶意磁盘映像 `Maccy.dmg` 后，木马主程序绕过 `osascript`，在自身进程内直接调用原生 AppKit `NSAlert` 渲染高仿系统密码弹窗，并通过动态链接 `libpam`（`pam_authenticate`）完成零子进程（无 `dscl` / `sudo` 派生）的本机口令真伪校验，校验通过后静默提取钥匙串与加密资产。

## 一、基础身份与静态指纹（实测 Objective-See 标杆 `M1A-04`）

- **归档 SHA-256**：`a149325ec7771f578278fe4503d33ead3687854d095f508f7f618e40ce97ff44`（[Objective-See](https://objective-see.org/malware.html)）
- **载体结构**：
  - `PamStealer/Maccy.dmg`（`307,332` B，UDIF 解压后 `1,525,760` B，伪装 macOS 热门开源剪贴板软件 `Maccy`）
  - `PamStealer/Maccy`（`942,880` B，ad-hoc 自签名 Rust Mach-O 可执行体）
- **核心对抗创新（双“零子进程”隐匿）**：
  1. **零 `osascript` 弹窗**：直接通过 AppKit `NSAlert` 渲染系统风格认证框，规避一切监控 `osascript` 命令行参数的传统规则；
  2. **零 `dscl` 进程口令校验**：实测符号表命中 **`libpam`**、**`pam_authenticate`** 与 **`SecItemCopyMatching`**——相比 AMOS / Banshee / MacSync 必须派生 `dscl . authonly` 子进程暴露在进程审计日志中，`PamStealer` 直接在当前进程内存里调用 macOS 原生 Pluggable Authentication Modules（`libpam`）做本地密码真伪测试，输错立即原位重弹，直至拿到真实管理员开机口令！

## 二、端侧四阶段交互行为链

1. **高仿开源工具下载站投毒**：借搜索引擎广告伪造 `maccyapp.com` 等高仿站诱导下载 `Maccy.dmg`（无正规 Apple 公证签名）。
2. **DMG 视觉向导绕过 Gatekeeper**：打开 `Maccy.dmg` 呈现伪装安装引导（含编译型 `.scpt` / JXA 二段变体），诱导用户右键打开或经隐私设置“仍要打开”放行。
3. **进程内原生 `NSAlert` + `libpam` 死循环逼密**：冷启动无主业务功能或极简占位，直接拉起高仿系统设置密码框，以 `pam_authenticate` 在进程内校验输入密码，输错或取消即在 1 秒内循环重弹。
4. **钥匙串与加密钱包收割**：密码验真后调用 `SecItemCopyMatching` 解锁读取 `login.keychain-db`、浏览器密码及桌面钱包数据。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据与防误报红线

- **同时突破 `osascript` 与 `dscl` 双盲区**：证明端侧检测绝不能绑定单一命令行特征（`osascript` 或 `dscl`）；必须将 **「非系统 `UserIAM`/`SecurityAgent` 进程弹出密码输入框 + 无取消按钮/输错循环重弹」** 与 **「非授权三方 ad-hoc 二进制链接调用 `libpam` / `pam_authenticate`」** 联合作为高敏阻断判据。
- **良性对照防误报红线（对照 `KeePassXC` / `Cryptomator`）**：合法密码管理器或加密盘只在用户主动打开 `.kdbx` 密码库时弹出**标注自身应用名与库路径的自有主密码框**，绝不冒充系统密码认证，也绝不调用 `libpam` 去验证用户的操作系统开机登录口令！
