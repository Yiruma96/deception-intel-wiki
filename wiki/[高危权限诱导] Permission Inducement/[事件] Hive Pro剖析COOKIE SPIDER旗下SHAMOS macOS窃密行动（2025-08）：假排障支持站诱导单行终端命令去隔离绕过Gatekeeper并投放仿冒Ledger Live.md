# [事件] Hive Pro剖析COOKIE SPIDER旗下SHAMOS macOS窃密行动（2025-08）：假排障支持站诱导单行终端命令去隔离绕过Gatekeeper并投放仿冒Ledger Live

- **追踪批次**：`Hop-162B`
- **涉及地区**：全球（美、英、日、中、加、墨、意、哥伦比亚等）
- **披露/更新时间**：2025-08
- **§0 准入自检**：Hive Pro威胁通告拆解COOKIE SPIDER运营的SHAMOS（AMOS变种）全球macOS窃密行动：借恶意广告与假macOS技术排障站诱导执行单行终端命令，自动剥离Gatekeeper隔离属性并运行AppleScript侦察窃取钥匙串、浏览器、备忘录与钱包，还进一步投放高仿Ledger Live木马应用（M2+M3+M4）。

## 1. 机制与诱骗面综述

依据Hive Pro发布的《New SHAMOS Stealer Exploits One-Line Commands on macOS》威胁通告（呼应CrowdStrike 2025-08拦下300+客户环境遭袭的观测）：威胁组织COOKIE SPIDER自2025年6月起面向美、英、日、中、加、意等全球多国macOS用户开展大规模SHAMOS（AMOS变种）投放。攻击者通过恶意广告将搜索macOS故障排除的用户导流至高仿技术支持门户，诱导复制并执行单行终端排障命令。命令落地SHAMOS后先执行反虚拟机检查并主动清除Apple Gatekeeper隔离属性，再调用AppleScript收集主机信息并打包窃取浏览器、钥匙串、Apple Notes与加密钱包；更具破坏性的是，SHAMOS还会向受害者主目录追加投放伪装为正版**Ledger Live**硬件钱包客户端的二次木马应用，实施长期加密资产钓鱼替换。

## 2. 端侧四阶段交互链

1. macOS用户搜索系统故障解决方案，点击恶意广告进入高仿真技术支持门户网站 → 2. 网页提供看似官方的单行终端修复命令，诱导受害者复制粘贴至Terminal运行 → 3. SHAMOS落地后执行反沙箱检测并清除Gatekeeper隔离属性，调用AppleScript搜刮钥匙串、浏览器Cookie、Notes与钱包文件外传 → 4. 恶意程序进一步下载并伪装正版Ledger Live等高信任桌面应用潜伏驻留，持续诱骗受害者输入钱包助记词与主密码

## 3. 核心要点提炼

> SHAMOS将“假macOS排障支持站单行命令去隔离（M3）+ AppleScript钥匙串收割（M4）+ 投放仿冒Ledger Live二次持久化（M2）”无缝串联，实现了个人窃密到长期钱包钓鱼的纵深打击。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应拦截任何经终端单行`curl`/`wget`/Base64管道执行后立即清除隔离属性并调用AppleScript遍历钥匙串/Notes的行为，同时监控向用户主目录写入未公证仿冒金融/钱包应用（如假Ledger Live）的二次落盘；3B Agent应对假排障网站诱导终端粘贴单行命令实时阻断。

## 5. 一手验证来源

- [New SHAMOS Stealer Exploits One-Line Commands on macOS - Hive Pro](https://www.hivepro.com/threat-advisory/new-shamos-stealer-exploits-one-line-commands-on-macos)
