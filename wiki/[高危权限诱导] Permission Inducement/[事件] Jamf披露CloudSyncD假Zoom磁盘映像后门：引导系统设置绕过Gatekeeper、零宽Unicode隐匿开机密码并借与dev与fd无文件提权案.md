---
title: "[事件] Jamf披露CloudSyncD假Zoom磁盘映像后门：引导系统设置绕过Gatekeeper、零宽Unicode隐匿开机密码并借与dev与fd无文件提权案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-112B"
ui_self_check: "高仿Zoom安装器的.dmg磁盘映像图文指导用户在“系统设置”手动覆写Gatekeeper保护，随即弹出假授权框本地验证开机密码——不外传而是用零宽Unicode字符埋进诱饵配置文件，再用sudo提权运行Universal Mach-O后门。"
---

# [事件] Jamf披露CloudSyncD假Zoom磁盘映像后门：引导系统设置绕过Gatekeeper、零宽Unicode隐匿开机密码并借与dev与fd无文件提权案

## 0. §四.4 界面诱骗一句话自检
> 高仿Zoom安装器的.dmg磁盘映像图文指导用户在“系统设置”手动覆写Gatekeeper保护，随即弹出假授权框本地验证开机密码——不外传而是用零宽Unicode字符埋进诱饵配置文件，再用sudo提权运行Universal Mach-O后门。

## 1. 事件摘要与核心载体
Infosecurity Magazine 援引 Jamf Threat Labs（2026 年 9 月底披露）深度逆向了从测试态迅速投入实网多域名 C2 运营的新型 macOS 双阶段后门 **`CloudSyncD`**。该木马以高度逼真的假 `Zoom` 安装器 `.dmg` 磁盘映像形式传播，窗口内置明确指引教唆受害者进入 macOS `System Settings` 手动覆盖安全限制以绕过 Gatekeeper；运行后弹出伪造系统授权密码框并在本地核验口令有效性——与传统窃密木马第一时间把密码发往 C2 不同，**`CloudSyncD` 从不外传密码，而是用零宽 Unicode 字符作为隐匿标记将密码埋藏在本地诱饵配置文件中**，继而尝试经 `/dev/fd` 文件描述符无文件执行内嵌的 Apple Silicon + Intel 通用（Universal）Mach-O 二阶段载荷，若无文件执行受阻则退回临时落盘并**调用 `sudo` 填入窃取的密码直接以 Root 特权启动驻留后台的 `cloudsyncd` 加密后门**。

## 2. 端侧交互行为链（4 阶段）
1. **L0 高仿Zoom安装器DMG分发**：向企业与个人 Mac 用户投递外观酷似正版 `Zoom` 客户端的 `.dmg` 磁盘映像。
2. **L1 系统设置图文指引绕过Gatekeeper**：映像内嵌步骤说明，诱导受害者前往 `System Settings` 覆写 Gatekeeper 拦截放行假安装器。
3. **L2 假授权框本地验密并借零宽Unicode藏入诱饵配置**：弹出伪造系统密码框核验登录密码，将其夹带零宽 Unicode 标记隐蔽写入本地诱饵配置文件而非直接网络外泄。
4. **L4 经/dev/fd无文件或sudo提权运行Universal Mach-O后门**：尝试通过 `/dev/fd` 内存执行或临时落盘配合 `sudo` 提权拉起 `cloudsyncd`，在用户主目录建隐藏工作区并上报硬件指纹。

## 3. 权威披露原话与界面诱骗信号
> Jamf Threat Labs 剖析揭示，CloudSyncD 假 Zoom 安装器把骗来的开机密码用零宽 Unicode 字符藏进诱饵配置文件，专用于本地 /dev/fd 无文件或 sudo Root 提权执行通用架构后门，规避了传统外传密码的网络告警。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：扫描 `.dmg` 内假冒 `Zoom` 图标但缺乏 Zoom 官方 Team ID 签名的应用包，以及二进制中解析零宽 Unicode 字符（`U+200B`/`U+FEFF`）提取配置与调用 `/dev/fd` 执行的代码。
- **page-tagger（页面打标）**：拦截任何冒充 `Zoom` 安装器却图文教唆前往 `System Settings -> Privacy & Security` 手动解除 Gatekeeper 拦截的窗口。
- **HSDR + 3B Agent**：监控非系统进程弹出伪授权框后不访问钥匙串却随即派生 `sudo` 拉起用户主目录隐藏路径下的 Universal Mach-O 进程并建立加密 C2 长连接。

## 5. 权威一手信源
- [CloudSyncD macOS Backdoor Hides Behind Fake Zoom DMG, Guides Gatekeeper Override & Conceals Password with Zero-Width Unicode - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/cloudsyncd-macos-backdoor-fake/)
