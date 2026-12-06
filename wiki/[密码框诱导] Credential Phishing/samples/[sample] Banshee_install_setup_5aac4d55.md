---
sha256: 5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972
family: "Banshee"
package: "install_setup_v1.2.0.dmg / banshee"
app_name: "System Preferences (spoofed)"
track: 密码框诱导
source: Objective-See / Elastic Security Labs / MalwareBazaar
first_seen: "2024-11 / 2026-12"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者在 macOS 上运行伪装为软件安装包的 Banshee Stealer 后，木马静默关闭系统提示音并每 30 秒循环弹出标题冒充 System Preferences 的假密码框，经本机目录认证验真后窃取钥匙串、浏览器 Cookie 与 8 类加密钱包。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Banshee.zip"
sample_on_disk: true
---

# [深度样本剖析] Banshee Stealer / `install_setup_v1.2.0.dmg`（`5aac4d558554` · 30 秒高频死循环假系统密码框 × 静音掩护与 TCC 重置实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Banshee.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Banshee.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Banshee.zip`)

> **§4.4 界面诱骗一句话自检**：`Banshee` macOS 窃密器（含本机标杆源码+二进制归档 `5aac4d558554` 及 2026-12-03 在野新变体 `Chrome_6.53` `f3309b78a408`）在通过仿冒安装映像绕过 Gatekeeper 后，主动通过系统脚本将主机音量静音，并以 30 秒超短超时循环弹出标题冒充 `"System Preferences"` 的假系统更新密码框（逐字原话 `"To launch the application, you need to update the system settings. Please enter your password."`），配合本机口令验真与 `tccutil reset` 窃取钥匙串、Safari 二进制 Cookie 与主流加密钱包。

## 一、实测样本指纹与源码模块剖析（Objective-See 标杆 `M1A-03` + 2026-12 变体）

- **标杆归档 SHA-256**：`5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972`（含泄露 Objective-C 完整工程 `System.m`、`Browsers.m`、`Wallets.m`、`AntiVM.m`、`Sender.m`、未签名 Mach-O `banshee` `920,200` B 及 ad-hoc 自签映像 `install_setup_v1.2.0.dmg`）
- **2026-12-03 活跃在野变体**：`Chrome_6.53_f3309b78a408.macho`（SHA-256 `f3309b78a408...`，伪装 Chrome 6.53 客户端，持续沿用同源假更新分发路线）
- **目标资产清单**：`login.keychain-db`、`Cookies.binarycookies`、以及 `Exodus`、`Electrum`、`Ledger Live`、`MetaMask`、`Coinbase`、`Phantom`、`Binance`、`Atomic Wallet` 等加密钱包。

## 二、实测提取的逐字诱骗话术与反感知对抗细节

1. **逐字系统设置更新假密码框原话（提取自 `System.m` / 临时脚本 `/tmp/tempAppleScript.scpt`）**：
   > 标题：**`"System Preferences"`**
   > 正文：**`"To launch the application, you need to update the system settings \n\nPlease enter your password."`**
   > 视觉与强迫参数：附带系统警告图标（`with icon caution`）、隐藏密码输入（`with hidden answer`），且设定 **`giving up after 30`**（相比 AMOS 的 150 秒缩短至 **30 秒高频逼迫**，显著加大心理压迫感！）。
2. **听觉感知屏蔽（静音掩护）**：
   - 在触发弹窗及后台操作前后显式调用音量控制脚本将输出静音（`set volume with output muted` / 操作后恢复 `without output muted`），避免异常弹窗提示音或系统报错叮咚声引起受害者警觉。
3. **本机验真与权限重置**：
   - 调用 `dscl /Local/Default -authonly` 校验输入口令真伪，并在二进制中检出 **`tccutil reset`** 相关控制逻辑以辅助重置隐私授权状态。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）防御判据

- **“先静音 + 短周期重弹假系统设置密码框”复合行为特征（HSDR + 3B Agent）**：非多媒体播放类且无 Apple 公证的 ad-hoc 安装包，在冷启动无主业务窗口情况下先修改系统静音状态、紧接着拉起标题为 `"System Preferences"` 且索要系统密码的模态对话框，并在 30 秒内高频重弹 + 触发本机 `dscl` 验密，可实现极高置信零误报拦截。
- **防误报边界**：与 `KeePassXC` 等合法密码库仅在用户点击解锁特定数据库文件时展示自有品牌窗不同，`Banshee` 明确冒充 `"System Preferences"` 并编造 `"update the system settings"` 借口骗取操作系统开机密码，语义与宿主身份均直接越界。
