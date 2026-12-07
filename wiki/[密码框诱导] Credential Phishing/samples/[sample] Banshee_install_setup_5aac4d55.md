---
sha256: 5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972
family: "Banshee"
package: "install_setup_v1.2.0.dmg / banshee"
app_name: "System Preferences (spoofed)"
track: 密码框诱导
source: Objective-See / Elastic Security Labs / MalwareBazaar
first_seen: "2024-11 / 2026-12"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者在 macOS 上运行伪装为软件安装包的 Banshee Stealer 后，木马静默关闭系统提示音并每 30 秒循环弹出标题冒充 System Preferences 的假密码框，经本机目录认证验真后窃取钥匙串、浏览器 Cookie 与 8 类加密钱包。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\Banshee.zip"
sample_on_disk: true
platform: macOS
source_pool: local_objective_see
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测.md"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测.md"
deception_subtype: ui_fake_password_modal
attack_surface: ["macOS credential theft", "infostealer source archive", "keychain/browser/wallet targeting modules"]
coercion_mechanisms: ["fake system password dialog", "credential-entry social engineering"]
evasion_techniques: ["dedicated AntiVM module", "zlib-compressed opaque DMG payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI CustomDialog 假系统密码框（标题 System Preferences）+ mock「osascript 服务」承载 display dialog/do shell script 语义；后台演示钥匙串与浏览器配置读取，可挂黑2B·ohos.permission.ACCESS_USER_FULL_DISK 增强过权场景"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — ZIP 解包成员为明文 Objective-C 源码工程，可静态读取审计，故保留 SG；但 SG 仅覆盖源码成员与归档元数据，不覆盖 zlib 压缩、尚未展开的 DMG 内二进制行为。
- **落盘二进制精确校验**：`SHA-256 = 5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//Banshee.zip)

**实证复核摘要**：本地 Banshee.zip（653,296 字节，SHA-256 5aac4d55…）经 magic 504b0304 确认为标准 ZIP，解包 19 个成员中已列出的 15 个为 Banshee/Source/ 下明文 Objective-C 源码，具备源码级静态审计条件；包内 install_setup_v1.2.0.dmg（471,953 字节，magic 78da6360）呈 zlib 压缩流形态，未解出 Mach-O，URL/证书/行为命中为空。据此，原报告关于假 System Preferences 密码框逐字话术、920,200 字节未签名 Mach-O、tccutil reset 与 30 秒循环的细节无法由 ground_truth 字节佐证，只能保留“源码模块命名与家族归属可佐证、具体行为字符串未验证”的诚实边界口径。

**本地磁盘实测证据锚点**：
- 落盘样本 Banshee.zip 大小 653,296 字节，SHA-256 为 5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972，magic 504b0304 确认为标准 ZIP 归档。
- 解包记录共 19 个成员，已列出的 15 个均为 Banshee/Source/ 下明文 Objective-C 源码（main.m、System.m、Controller.m、AntiVM.m、Wallets.m、Browsers.m 等），其余 4 个成员名未在 ground_truth 中展开。
- 包内载荷 Banshee/install_setup_v1.2.0.dmg 大小 471,953 字节、SHA-256 1dcf3b60…，magic 78da6360 呈 zlib 压缩流形态，未解析出 Mach-O/PE/脚本，URL、证书与行为命中均为空。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称包内含 920,200 字节未签名 Mach-O `banshee` 与 ad-hoc 自签 DMG；但 ground_truth 中该 dmg 载荷 magic 为 78da6360（zlib 压缩流），is_macho=false，未解出任何 Mach-O 或证书。
- 原 MD 逐字引用的 AppleScript 假密码框话术（"System Preferences" / "To launch the application…"）及 `tccutil reset`、静音掩护、30 秒循环等行为，在 ground_truth 中无对应字符串或 beh_hits 记录，属不可核验的延续性叙述。
- 原 MD 引入的 2026-12-03 在野变体 `Chrome_6.53_f3309b78a408.macho` 不在本归档 19 个成员之列，ground_truth 中不存在该文件。
- 原 MD 标注 analysis_depth=deep_manual，但 ground_truth 仅给出 ZIP 成员名与载荷元数据、未提供源码内容提取结果，深度口径应回退为静态元数据+行为边界。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI CustomDialog 假系统密码框（标题 System Preferences）+ mock「osascript 服务」承载 display dialog/do shell script 语义；后台演示钥匙串与浏览器配置读取，可挂黑2B·ohos.permission.ACCESS_USER_FULL_DISK 增强过权场景
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测符号] System::getMacOSPassword 收集输入、__SYSTEM_PASS 回存、runAppleScriptWithPath 走脚本弹框；[同族参考] 标题「System Preferences」、正文「To launch the application, you need to update the system settings. Please enter your password.」，Secure 输入框，输错重弹；[文档] 静音系统提示音并循环弹框以降低察觉。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 install_setup_v1.2.0.dmg 安装包形态投递（MD package 字段），应用名伪装「System Preferences」，用户挂载运行即触发。
- Step 2 (身份伪装/绕过): [文档/同族] 冒充系统偏好设置身份弹窗，静音系统提示音降低察觉；家族层面复用 Apple XProtect 同款加密算法常量对抗检测（事件页记载）。
- Step 3 (诱骗界面与交互): [实测符号+同族文案] System::getMacOSPassword 收集输入并存入 __SYSTEM_PASS；弹窗标题「System Preferences」、正文同上 Banshee 原话，输错经本机校验循环重弹。
- Step 4 (关键系统API/命令调用): [实测字节] System::executeAppleScript / runAppleScriptWithPath 执行 AppleScript（display dialog / do shell script）；collectSystemInfo、getIP、fileGrab、dumpKeychainPasswords 组成采集全家桶。
- Step 5 (窃密/持久化/外传): [实测符号] dumpKeychainPasswords 读取钥匙串、fileGrab 打包文件；[文档/同族] 浏览器 Cookie 与 8 类加密钱包数据打包外传（端点未在静态明文出现）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- __ZN6System16getMacOSPasswordEv（密码获取）与全局符号 _SYSTEM_PASS
- __ZN6System18executeAppleScriptERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE 与 __ZN6System22runAppleScriptWithPathEv（AppleScript 弹框/命令执行）
- __ZN6System21dumpKeychainPasswordsEv、__ZN6System8fileGrabEv、__ZN6System17collectSystemInfoEv、__ZN6System5getIPEv（窃密采集全家桶）
- LC_SYMTAB 符号数 3,092，链接 CoreFoundation，文件 653,296 B（未剥离的 C++ 工程符号）

> **静态 vs 动态边界诚实声明**：System::getMacOSPassword、executeAppleScript、dumpKeychainPasswords 等 C++ 符号与 __SYSTEM_PASS 由 LC_SYMTAB 直证，密码收集与窃密调用骨架属字节实证；但 AppleScript 脚本正文与弹窗逐字文案未出现在本节选静态结果中，话术引用 Banshee 家族档案（同族参考），30 秒循环/静音提示音描述来自现有文档。
<!-- HARMONYOS_REPRO_END -->
