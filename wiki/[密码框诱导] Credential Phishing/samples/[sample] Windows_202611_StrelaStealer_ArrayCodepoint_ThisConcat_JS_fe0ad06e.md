---
title: "Windows 2026-11 StrelaStealer 邮箱凭据窃密 JS（整数码点数组 + this 动态拼装 eval 混淆实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "StrelaStealer-JS"
sha256: "fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8"
first_seen: "2026-11-12"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fe0ad06eb394fc17\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip"
parent_page: "[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马.md"
attack_surface: ["Windows-WSH-JScript-Loader", "Windows-Outlook-Thunderbird-Mail-Theft"]
coercion_mechanisms: ["numeric-invoice-attachment-pretext"]
evasion_techniques: ["global-this-dynamic-eval-lookup", "integer-array-arithmetic-payload-encoding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 StrelaStealer 邮箱凭据窃密 JS（整数码点数组 + this 动态拼装 eval 混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8` |
| **归档 SHA-256（MalwareBazaar）** | `fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8` |
| **原始文件名 / 类型** | `1069213721858624703.js` / `js`（`25,700` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `StrelaStealer-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-12` / `js, StrelaStealer` |
| **本地解包实样路径** | [fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fe0ad06eb394fc17/fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fe0ad06eb394fc17\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js`) |
| **本地原始加密归档路径** | [fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip`) |
| **挂载父页面** | [[[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-11-12 实时捕获的欧洲定向邮箱凭据窃密器 **`StrelaStealer` 纯 JScript 变种**（`1069213721858624703.js`，区别于早期 456 字节 `.svg` 克隆模板）。样本彻底隐藏 `eval`/`Function` 字面量，改用全局对象动态索引 **`cdkltlrz = this; zlznrtyhu = cdkltlrz[sabzq+xubmsktid+szbtayyki+kaillgfew]`** 拼出动态求值器，并在内存中对超长整数编码数组（`[4702,6750,8798,77...]`）解码释放 `StrelaStealer` DLL，专攻窃取企业终端 **Microsoft Outlook 与 Mozilla Thunderbird** 本地存储的 IMAP/SMTP 登录账号与密码。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `25,700` 字节
- 隐式全局对象反射执行：`this[var1+var2+var3+var4](...)` 规避常规 `eval(` 字面量规则。
- 专攻企业邮件客户端凭据库：为下一跳 BEC（商业邮件入侵）与内网横向钓鱼提供高可信合法邮箱账号。

## 4. 真实诱导与攻击链还原

以数字编号发票压缩包投递 `.js` -> `wscript.exe` 通过全局 `this[concat]` 反射解码大整数数组 -> 释放/加载 `StrelaStealer` -> 静默抽取 Outlook 注册表凭据与 Thunderbird `logins.json`/`key4.db` 外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 JScript 中 `this[拼接变量](...)` + 超长数值数组特征静态检出；`HSDR` 在 `wscript.exe` 派生异常载荷或访问 Outlook/Thunderbird 凭据存储时强阻断。
