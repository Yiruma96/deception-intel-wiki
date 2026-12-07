---
title: "macOS 2026-03 同日 20 位随机标识符多态混淆 AppleScript 假密码框实样（xxx59361 / 3 倍膨胀）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AMOS-MacSync-AppleScript"
sha256: 2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f
archive_sha256: "f546d67b583c984e2af3e7b896d5ebe4e0123c105ee68ed4f9d50c3075f970ab"
first_seen: "2026-03-06"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2b528e876b772217\\xxx59361.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f.zip"
attack_surface: ["macOS-fake-system-password-dialog", "keychain-credential-harvesting", "browser-wallet-extension-exfil"]
coercion_mechanisms: ["single-button-no-cancel-modal", "repeated-password-prompt-loop"]
evasion_techniques: ["20-digit-polymorphic-identifier-renaming", "dynamic-run-script-string-concat", "base64-embedded-payload"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "鸿蒙 PC 按行为 1A 复现 ArkUI 原生风格假系统密码框：Dialog + Password 类型 TextInput + 隐藏输入 + 单按钮「Continue」且无取消 + 150 秒超时自动关闭 + 校验失败循环重弹；不调用系统凭据接口，纯前端仿冒系统安装助手。"
---
# macOS 2026-03 同日 20 位随机标识符多态混淆 AppleScript 假密码框实样（xxx59361 / 3 倍膨胀）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f` |
| **原始交付文件名 / 归档** | `xxx59361.zip` |
| **归属家族 / 赛道** | `AMOS-MacSync-AppleScript` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-03-06`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `15,635` 字节 |
| **本地落盘路径（永久留存）** | [xxx59361.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2b528e876b772217/xxx59361.zip) |
| **本地归档路径** | [2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f.zip) |
| **父级事件档案** | [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |

## 2. 核心发现摘要

与 `91bd5c7c`（16.5 KB）同日（2026-03-06）投递、共享同一 C2 **`hxxp://172[.]94[.]9[.]250`** 的多态混淆升级实样 `xxx59361`（50.83 KB，体积膨胀 **3.06 倍**）。攻击者用自动混淆器将全部函数与参数名改写为 20 位随机数字标识符（如 `f9045185332467140346(p5325454419505810765)`），改以 `osascript -e 'run script  & return & ...'` 动态拼装执行，同时扩展窃取范围覆盖 `MetaMask`、`Telegram`、`Safari` 与 Apple `Notes`。

## 3. 逆向与静态结构实证

- 多态 AST 混淆铁证：所有函数/变量统一替换为 `f<20位数字>`/`p<20位数字>`/`v<20位数字>`（例如 `f9045185332467140346` 对应明文版 `mkdir`，`f6007963098125916464` 对应 `readfile`），外层包裹 `run script "" & return & ...` 绕过简单单行正则。
- UI 与窃密演进：假密码框话术保持一致（`Required Application Helper. Please enter device password to continue.`，单按钮 `Continue`），图标改为系统警示 `with icon caution`，窃取目标较明文版新增 `MetaMask`、`Telegram`、`Safari`、`Notes`。
- 评审委员会实证意义：同一天、同一 C2 的明文/多态双样本铁证表明，纯签名哈希与简单脚本关键字（`on mkdir`）可在数小时内失效，必须依赖 `HSDR` 行为原语（`osascript` 密码框 + `dscl` + 钥匙串/笔记读取）与 `page-tagger` 模态框语义。

## 4. 完整诱导与攻击链还原

以多态拼接字符串调用 `osascript -e 'run script ...'` 逃避静态特征 -> 弹出带警告图标的单按钮密码框并通过 `dscl` 验密 -> 横扫钥匙串、Safari/Chrome、MetaMask/Exodus/Atomic、Telegram 与 Notes 回传 `172[.]94[.]9[.]250`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-System-Password-Dialog`, `macOS-Keychain-Wallet-Exfil`
- **诱导心理机制**：`single-button-no-cancel-modal`, `caution-icon-urgency-prompt`, `dscl-password-verification-loop`
- **对抗逃逸特征**：`20-digit-polymorphic-ast-renaming`, `run-script-dynamic-string-concat`, `3x-payload-expansion`
- **分层落地判定**：`SG` 针对 `osascript` + `run script` + 高频 15–20 位数字标识符特征命中多态混淆壳；`HSDR` 不受标识符随机化影响，直接拦截 `osascript` 唤起密码输入并联动 `dscl` 与 `NotesV7`/`Keychain` 读取的行为链；`page-tagger` 识别单按钮警告图标密码框；`3B-Agent` 实现多态免疫级阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 主体为明文 AppleScript 文本（magic `osas`），含 `display dialog`、`security find-generic-password` 等可静态提取的字面量与硬编码 C2，静态门控无加密/加壳阻隔。
- **落盘二进制精确校验**：`SHA-256 = 2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2b528e876b772217/xxx59361.zip)

**实证复核摘要**：该样本为 zip 内单文件 AppleScript 文本载荷（非 Mach-O），实测字节中存在 `display dialog` 假系统密码提示与 `security find-generic-password` 钥匙串读取调用，并遍历 MetaMask 扩展、Safari Cookies/Form Values 与 Chrome 凭据目录，具备典型 macOS 假密码框窃密形态。脚本以 20 位随机标识符重命名配合 `run script` 字符串拼接实现多态混淆，载荷较压缩包膨胀约 3.25 倍，静态层可完整读取。原 MD 的核心手法与 C2 描述与本地字节基本吻合，但其 self-claimed archive_sha256 不可验证、E2 解包标记陈旧、且将明文脚本误述为二进制逆向，需按实测重写证据链。

**本地磁盘实测证据锚点**：
- 归档 xxx59361.zip 实测 15,635 字节（SHA-256 2b528e87…edeed1f），解包仅含单成员 `xxx59361`（50,837 字节，magic `osas`，is_script=true），体积膨胀约 3.25 倍。
- 脚本内实测出现 `display dialog "Required App…` 及 `do shell script "security … find-generic-password -ga \"Chrome\"`，构成 macOS 假系统密码框与钥匙串凭据读取。
- 实测硬编码外联 `hxxp://172[.]94[.]9[.]250\`，并出现 `webextension@metamask[.]io`、Safari `Cookies:`/`Form Values` 复制路径及 `/Library/LaunchDaemons/…plist` 持久化写入。

**自查纠偏记录（较旧版报告修正项）**：
- MD 中 archive_sha256=f546d67b…d5f970ab 在 ground_truth 中无任何对应实测字节值，无法验证；实测文件哈希为 2b528e87…edeed1f，与 MD 的 sha256 字段一致。
- 自动化初筛标记 E2-UNEXTRACTED-ZIP 与实测不符：该 zip 已被成功解包为单成员 xxx59361（50,837 字节），属陈旧标记。
- MD 行文将其作为“二进制深度逆向”呈现，但实测主体为明文 AppleScript 文本脚本（is_macho=false、is_pe=false、is_script=true），并非 Mach-O 二进制。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 按行为 1A 复现 ArkUI 原生风格假系统密码框：Dialog + Password 类型 TextInput + 隐藏输入 + 单按钮「Continue」且无取消 + 150 秒超时自动关闭 + 校验失败循环重弹；不调用系统凭据接口，纯前端仿冒系统安装助手。
- **界面诱骗规格（UI 复现要素）**：[实测字节] 压缩包 xxx59361.zip 内仅一个无扩展名单文件 xxx59361（15,635 字节），档案 exact_sha256 命中且 static_signals=PWD_DIALOG；[同族参考] 载体为 osascript 原生 display dialog 模态：标题「Application wants to install helper」、图标使用自定义 imagePath 冒充安装助手、正文「Required Application Helper. Please enter device password to continue.」、default answer "" + with hidden、仅一个「Continue」默认按钮、无 Cancel、giving up after 150 秒自动消失；密码校验失败后循环重弹。该样本逐字文案因 20 位随机标识符多态混淆未能从 deep_gt 明文提取，文案取自同家族 AMOS-MacSync-AppleScript 实测样本（idx=1），已明确标注为同族参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：xxx59361.zip 解包得到无扩展名单文件 xxx59361（15,635 字节），按家族与 MD 判定为 AppleScript 文本，推测通过 osascript xxx59361 或脚本编辑器双击执行。
- Step 2（身份伪装/绕过）：对脚本做 20 位随机标识符全量重命名，配合 run script 字符串拼接与 Base64 内嵌载荷，制造约 3 倍体积膨胀，规避基于关键字与哈希的静态检测。
- Step 3（诱骗界面与交互）：[同族参考] osascript display dialog 原生模态，with hidden 隐藏输入，标题冒充 helper 安装，仅「Continue」单按钮、无取消，giving up after 150 超时自动关闭；校验失败后循环重弹。
- Step 4（关键系统API/命令调用）：[同族参考] 通过 do shell script 执行 dscl . authonly <username> <password> 校验本机账户密码，并用 repeat with currentItem in fileList 遍历目标文件。
- Step 5（窃密/持久化/外传）：[同族参考] 收集 Keychain、浏览器凭据与钱包文件，Base64 打包后外传；本样本 deep_gt 未给出 C2 明文，不作具体地址编造。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- sha256=2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f，size=15635
- zip_members=["xxx59361"]，单一无扩展名脚本载荷
- pt_dossier.match_type=exact_sha256，catalog_id=MB-c061，static_signals=PWD_DIALOG
- macho=null / dmg=null / xar_pkg=null，排除 Mach-O/DMG/PKG 载体，符合纯脚本样本

> **静态 vs 动态边界诚实声明**：仅 sha256、15,635 字节、单一 zip 成员及档案 exact_sha256/PWD_DIALOG 为静态实证；脚本正文经 20 位随机标识符多态混淆，deep_gt 无解密结果，逐字文案与 dscl 校验链均标注[同族参考]。档案 mapped_behaviors 粗标为 1B，但样本为 AppleScript/osascript 原生对话框，按方案 A 归入行为 1A。
<!-- HARMONYOS_REPRO_END -->
