---
title: "[APT] 朝鲜BlueNoroff发起GhostCall与GhostHire行动：伪装视频会议与求职诱饵在macOS重命名com.apple.TCC目录离线篡改TCC.db越权案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-10"
hop: "Hop-110B"
ui_self_check: "受害者因虚假商务视频会议排障（GhostCall）或Web3高薪招聘考核（GhostHire）运行下载脚本，木马直接重命名用户态com.apple.TCC目录并离线改写TCC.db，在免弹窗情况下篡夺摄像头、麦克风、自动化与桌面文稿全权。"
---

# [APT] 朝鲜BlueNoroff发起GhostCall与GhostHire行动：伪装视频会议与求职诱饵在macOS重命名com.apple.TCC目录离线篡改TCC.db越权案

## 0. §四.4 界面诱骗一句话自检
> 受害者因虚假商务视频会议排障（GhostCall）或Web3高薪招聘考核（GhostHire）运行下载脚本，木马直接重命名用户态com.apple.TCC目录并离线改写TCC.db，在免弹窗情况下篡夺摄像头、麦克风、自动化与桌面文稿全权。

## 1. 事件摘要与核心载体
Kaspersky GReAT（Securelist）深度披露朝鲜 `Lazarus` 旗下专攻金融与 Web3 行业的精锐分支 `BlueNoroff` 发起的双线定向行动 **`GhostCall`**（假冒风险投资或合作伙伴视频会议故障诱饵）与 **`GhostHire`**（假冒高薪技术岗位面试与代码考核）。针对 macOS 受害者，攻击者诱导运行伪装会议客户端更新或考核环境初始化脚本，其下载器脚本内置一套精准的 **TCC（Transparency, Consent, and Control）绕过例程**：通过先将当前用户目录下的 `com.apple.TCC` 文件夹重命名，继而对副本中的 `TCC.db` SQLite 数据库实施离线编辑注入授权条目再回填，从而在不触发任何原生隐私同意弹窗的前提下，直接攫取对摄像头、麦克风、AppleEvents 自动化控制以及受保护的 `Documents`、`Downloads`、`Desktop` 文件夹的访问特权。

## 2. 端侧交互行为链（4 阶段）
1. **L0 伪造商务视频会议（GhostCall）与招聘考核（GhostHire）**：攻击者在 Telegram/LinkedIn 冒充知名投资人或猎头，制造音视频故障或考核环境依赖诱骗 Mac 目标下载执行脚本/安装器。
2. **L1 诱导免Gatekeeper执行下载器脚本**：利用会议急迫感或命令行初始化指南诱导受害者在终端或伪安装器中放行第一阶段下载脚本。
3. **L2 重命名用户com.apple.TCC目录离线注入TCC.db**：脚本移花接木重命名用户态 `com.apple.TCC` 路径并离线向 `TCC.db` 写入授权记录，试图绕过系统摄像头、麦克风、AppleEvents 与受保护目录隐私审批。
4. **L4 全量开发钱包资料与音视频监控窃密**：无声读取桌面、文稿、下载目录中的助记词、密钥库与浏览器凭据，并利用 AppleEvents 控制终端/浏览器实现深度持久化。

## 3. 权威披露原话与界面诱骗信号
> Kaspersky 逆向证实，BlueNoroff 在 GhostCall 与 GhostHire 行动中针对 macOS 专门编写了重命名用户 com.apple.TCC 目录并离线修改 TCC.db 的绕过模块，企图一次性夺取相机、麦克风、自动化及桌面文稿全部隐私特权。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测下载脚本或 Mach-O 中出现针对 `~/Library/Application Support/com.apple.TCC` 的 `mv`/重命名操作及 `sqlite3` `INSERT OR REPLACE INTO access` 语句。
- **page-tagger（页面打标）**：对非主流官方会议域名弹出“音视频组件缺失/会议插件更新”并引导运行 macOS 脚本的网页，以及陌生招聘考核要求运行闭源脚本的会话实施高危预警。
- **HSDR + 3B Agent**：监控任何非 `tccd` 进程试图重命名、复制或直接修改用户/系统 `com.apple.TCC` 目录及 `TCC.db` 文件的行为并立即阻断隔离。

## 5. 权威一手信源
- [BlueNoroff's GhostCall & GhostHire Campaigns: Renaming com.apple.TCC & Offline TCC.db Editing Bypass on macOS - Kaspersky Securelist](https://securelist.com/bluenoroff-apt-campaigns-ghostcall-and-ghosthire/117842/)
