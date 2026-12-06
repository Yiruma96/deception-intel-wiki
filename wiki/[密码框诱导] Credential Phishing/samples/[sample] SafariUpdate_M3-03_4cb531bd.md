---
title: "[sample] SafariUpdate.dmg 借 ToolbarAdvanced 系统齿轮图标假密码框与错误重输循环窃取六大加密钱包实测逆向（4cb531bd）"
type: sample-analysis
category: 密码框诱导
family: SafariUpdate Stealer
platform: macOS
sha256: 4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464
package: SafariUpdate.dmg
app_name: "SafariUpdate"
date_analyzed: 2026-12-06
parent_event: "../[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包.md"
attack_surface: macOS_FakePasswordBox
coercion_mechanisms: [system_icon_spoof, refusal_loop, invalid_password_reprompt, fake_crash_decoy]
evasion_techniques: [dscl_authonly_oracle, dmg_background_guide, native_cpp_osascript_wrapper]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, macOS, 密码框诱导, 假密码框, SafariUpdate, ToolbarAdvanced图标, 加密钱包窃取, 假崩溃善后, dscl校验]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4cb531bd83a1ebf4\\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：SafariUpdate 假浏览器更新窃密器（`SafariUpdate.dmg` / `4cb531bd`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4cb531bd83a1ebf4/4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb531bd83a1ebf4\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.dmg`)
> - 加密归档包：[4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464.zip`，密码 `infected`)

> **核心归档结论**：本样本（`SafariUpdate.dmg`，解压 2.95 MB，内嵌 3 张 DMG 引导背景图与 C++ 原生可执行体）是 macOS **「假浏览器更新 → 系统设置齿轮图标假密码框 → 报错重输死循环 → 六大钱包与钥匙串收割 → 假崩溃弹窗善后」** 完整工业化流水线的实测样板。样本在提示语末尾刻意拼接 13 个空白字符与格式化串（`"macOS needs to access System settings             %s\nPlease enter your password."`）配合系统原版高级设置图标 `ToolbarAdvanced.icns`；每当受害者输错密码，立即反馈 `"You entered invalid password."` 迫使重填，直至 `dscl /Local/Default -authonly` 验证通过；随后精准打包 `/Library/Keychains/login.keychain-db`、Chrome 主密钥及 **Electrum、MetaMask、Binance Chain Wallet、Phantom、Trezor Password Manager、Exodus Web3** 六大加密钱包，并在结束时弹出 `AlertStopIcon.icns` 假崩溃提示 `"Some error ocured while running the application."` 麻痹受害者。

---

## 一、样本元数据与目标资产指纹核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464` |
| **载体 / 体积** | `SafariUpdate.dmg`（压缩 1.61 MB，UDIF 解压 2.95 MB，含 `koly` 尾与 3 张 DMG 拖拽诱导背景图，2023 捕获 `M3-03`） |
| **执行形态** | C++ 原生 Mach-O 封装调用 `/usr/bin/osascript`（检出 `base64UrlEncode` 与 `pthread_mutex` 符号） |
| **伪装图标与标题** | 标题：`System Preferences`；图标：`ToolbarAdvanced.icns`（索密阶段）+ `AlertStopIcon.icns`（假崩溃善后阶段） |
| **本地口令校验机制** | `dscl /Local/Default -authonly`；校验成功落盘 `/password-entered` 与 `/Password` |
| **窃取目标资产清单** | `/Library/Keychains/login.keychain-db`、`security find-generic-password -ga 'Chrome'`、`/.electrum/wallets/`、`Exodus/exodus.wallet/`、`MetaMask`、`Binance Chain Wallet`、`Phantom`、`Trezor Password Manager`、`Exodus Web3` |

---

## 二、四阶段假密码框与假报错善后行为链

| 阶段 | 载体与命令/文本锚点 | UI 表现与心理操控剖析 |
| --- | --- | --- |
| **Stage 1：假 Safari 升级 DMG 拖拽诱导** | `SafariUpdate.dmg`（含 3 张背景引导图） | 以「Safari 浏览器安全更新」吸引下载，借助 DMG 背景图箭头指导用户绕过 Gatekeeper 提示运行内部程序。 |
| **Stage 2：系统设置齿轮图标 + 30 秒循环假密码框** | `osascript -e 'display dialog "macOS needs to access System settings             %s\nPlease enter your password." with title "System Preferences" with icon file "...ToolbarAdvanced.icns" default answer "" giving up after 30 with hidden answer'` | 盗用 macOS 原生系统偏好设置高级齿轮图标与标题 `"System Preferences"`，谎称是 `macOS` 自身需要访问系统设置；设 30 秒超时与隐藏密文输入，高度模拟官方授权对话框。 |
| **Stage 3：`dscl` 实时验密与「密码无效」强迫重填** | `dscl /Local/Default -authonly` + `"You entered invalid password."` | 若用户输入假密码或按错字符，样本立即给出逼真的系统级错误反馈 `"You entered invalid password."` 并重弹输入框，利用用户「自己输错了」的心理惯性获取 100% 正确的真实管理员密码。 |
| **Stage 4：六大钱包收割 + `AlertStopIcon` 假报错退场** | `login.keychain-db` + Chrome + 6 大加密钱包 + `display dialog "Some error ocured while running the application." with title "Error" with icon file "...AlertStopIcon.icns"` | 数据打包外发完成后，刻意展示带有红色感叹号系统图标的崩溃提示（连拼写 `ocured` 都显露黑产糙工），让受害者以为「更新包不兼容崩溃了」，完全不会联想到钥匙串和加密货币钱包已被掏空。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 阶段 | 逐字原文（二进制直采） | 修辞与心理意图 |
| --- | --- | --- |
| **主索密弹窗** | `macOS needs to access System settings             %s` / `Please enter your password.`（Title: `System Preferences`） | **冒充操作系统本体（`macOS needs to...`）**，并用多空格撑宽对话框宽度以对齐官方授权窗排版。 |
| **密码校验失败反馈** | `You entered invalid password.` | 强化弹窗可信度，迫使用户反复尝试直至输入真密码。 |
| **窃密后假崩溃善后** | `Some error ocured while running the application.`（Title: `Error`，Icon: `AlertStopIcon.icns`） | **认知收尾障眼法**：解释为何点击升级后没有任何 Safari 安装进度条出现。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱**：非苹果签名 DMG/Mach-O 同时包含 `ToolbarAdvanced.icns` + `dscl /Local/Default -authonly` + `login.keychain-db` + `Electrum / MetaMask / Phantom / Exodus` 路径串，静态即可 100% 判黑。
2. **HSDR 与 3B Agent**：
   - 在密码框弹出前/提交瞬间拦截「未公证宿主进程调用 `osascript` 借用 `CoreTypes.bundle` 系统图标请求 `with hidden answer` 密码」的越权模仿行为；
   - 将 **「冒充系统名（`macOS needs to...` / `System Preferences`）+ 真实进程归属为临时挂载卷 `/Volumes/SafariUpdate*` 下的未签名进程」** 作为跨桌面平台（macOS / HarmonyOS PC / Windows）通用零误报判据。
