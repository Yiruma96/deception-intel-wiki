---
title: "macOS 2026-03 同日 20 位随机标识符多态混淆 AppleScript 假密码框实样（xxx59361 / 3 倍膨胀）"
type: sample_analysis
track: "密码框诱导"
platform: "macOS"
family: "AMOS-MacSync-AppleScript"
sha256: "2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f"
archive_sha256: "f546d67b583c984e2af3e7b896d5ebe4e0123c105ee68ed4f9d50c3075f970ab"
first_seen: "2026-03-06"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b528e876b772217\xxx59361.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2b528e876b772217e575288ce2757183feb05735731efeaa70904fbededeed1f.zip"
attack_surface: ["macOS-Fake-System-Password-Dialog", "macOS-Keychain-Wallet-Exfil"]
coercion_mechanisms: ["single-button-no-cancel-modal", "caution-icon-urgency-prompt", "dscl-password-verification-loop"]
evasion_techniques: ["20-digit-polymorphic-ast-renaming", "run-script-dynamic-string-concat", "3x-payload-expansion"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
