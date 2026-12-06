---
title: "[事件] SentinelOne拆解macOS磁盘映像两步右键打开向导：伪Install PKG图标实为指向.hidden隐藏目录AES加密脚本的Finder替身案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-04"
hop: "Hop-108B"
ui_self_check: "挂载DMG磁盘映像后窗口展示清晰的两步图文教程引导右键点击“Install PKG”图标选择“打开”，而在Finder开启显示隐藏文件后可见该图标只是指向.hidden隐藏文件夹内混淆Shell脚本的替身（Alias）。"
---

# [事件] SentinelOne拆解macOS磁盘映像两步右键打开向导：伪Install PKG图标实为指向.hidden隐藏目录AES加密脚本的Finder替身案

## 0. §四.4 界面诱骗一句话自检
> 挂载DMG磁盘映像后窗口展示清晰的两步图文教程引导右键点击“Install PKG”图标选择“打开”，而在Finder开启显示隐藏文件后可见该图标只是指向.hidden隐藏文件夹内混淆Shell脚本的替身（Alias）。

## 1. 事件摘要与核心载体
SentinelOne 在对现代 macOS 恶意载荷七大主流混淆与逃逸技术的系统拆解中，还原了经典的磁盘映像“替身跳转（Finder Alias）+ 隐藏目录加密载荷”Gatekeeper 绕过诱骗范式。受害者挂载 `.dmg` 映像后看到带有两步图文指引的背景图，催促对窗口中央的 `Install PKG` 图标执行“右键 -> 打开（Right-click -> Open）”以越过苹果内建 Gatekeeper 限制；取证显示，该 `Install PKG` 并非真实的安装包，而是指向同卷宗下 `.hidden` 隐藏目录中轻度混淆 Shell 脚本的 Finder 替身（Alias）。用户一旦按向导右键确认运行，脚本即在 `/tmp` 下创建 12 位随机名目录，调用 `openssl enc -aes-256-cbc -d` 解密同目录数据文件，内存执行后立即自删痕迹。

## 2. 端侧交互行为链（4 阶段）
1. **L0 内容诱饵挂载定制DMG卷宗**：通过搜索广告或盗版资源站诱导下载并双击挂载伪装播放器或实用软件的 `.dmg` 磁盘映像。
2. **L1 两步图文向导诱导右键打开假PKG**：DMG 背景图清晰绘制“第一步右键点击 Install PKG，第二步选择打开”箭头说明，消解系统未验证开发者警告。
3. **L2 Finder替身透明跳转.hidden隐藏脚本**：用户右键打开 `Install PKG` 替身时，系统实际拉起隐藏目录 `/Volumes/.../.hidden/` 下的混淆 Bash 引导脚本（或 SHC 编译脚本）。
4. **L4 OpenSSL即时解密运行并抹除载荷**：脚本在 `/tmp/<12位随机名>` 中用 `openssl aes-256-cbc` 解密隐藏二进制执行并随即删除落地文件逃避事后取证。

## 3. 权威披露原话与界面诱骗信号
> 取证分析揭示，DMG 窗口中看似标准的 Install PKG 图标实则是指向 .hidden 隐藏目录内 Shell 脚本的 Finder 替身，攻击者借两步右键打开图文向导诱使用户亲手豁免 Gatekeeper 并触发 OpenSSL 解密执行链。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：挂载检测 `.dmg` 卷宗内是否存在指向点号隐藏目录（如 `.hidden`）可执行脚本的 Finder Alias/Symlink，以及脚本内嵌 `openssl enc -aes-256-cbc -d` 解密管道。
- **page-tagger（页面打标）**：对 DMG 窗口背景图含“Right-click -> Open”图文箭头且目标对象实为脚本或无签名 Bundle 的卷宗打高危伪安装器标签。
- **HSDR + 3B Agent**：监控从 `/Volumes/*/.hidden/*` 派生的 `/bin/bash` -> `openssl` -> `/tmp/` 临时可执行文件创建与瞬时自删行为链并实时拦截。

## 5. 权威一手信源
- [macOS Payloads: Hidden DMG .hidden Directory Script Aliases Behind Right-Click 'Install PKG' Gatekeeper Bypass Guides - SentinelOne](https://www.sentinelone.com/blog/macos-payloads-7-prevalent-and-emerging-obfuscation-techniques/)
