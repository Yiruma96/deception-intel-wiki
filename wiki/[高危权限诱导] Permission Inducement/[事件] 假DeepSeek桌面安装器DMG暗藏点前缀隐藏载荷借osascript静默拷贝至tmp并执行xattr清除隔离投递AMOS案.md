---
title: "[事件] 假DeepSeek桌面安装器DMG暗藏点前缀隐藏载荷借osascript静默拷贝至tmp并执行xattr清除隔离投递AMOS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球AI工具搜索用户"
date: "2025-02"
hop: "Hop-102B"
ui_self_check: "Mac用户下载挂载名为DeepSeek的桌面客户端DMG磁盘映像并点击安装引导后，后台osascript自动遍历已挂载磁盘卷寻获隐藏文件/Volumes/DeepSeek/.DeepSeek拷贝至/tmp，静默执行xattr -c清除隔离标记后拉起AMOS弹窗窃密。"
---

# [事件] 假DeepSeek桌面安装器DMG暗藏点前缀隐藏载荷借osascript静默拷贝至tmp并执行xattr清除隔离投递AMOS案

## 0. §四.4 界面诱骗一句话自检
> Mac用户下载挂载名为DeepSeek的桌面客户端DMG磁盘映像并点击安装引导后，后台osascript自动遍历已挂载磁盘卷寻获隐藏文件/Volumes/DeepSeek/.DeepSeek拷贝至/tmp，静默执行xattr -c清除隔离标记后拉起AMOS弹窗窃密。

## 1. 事件摘要与核心载体
Picus Security在MITRE ATT&CK `T1059`脚本解释器实战规程报告中还原了2025年初借国产大模型DeepSeek全球爆火之机大规模投递`Atomic macOS Stealer (AMOS)`的典型隐藏卷载荷拆盾链：攻击者制作高仿DeepSeek官方桌面版的DMG磁盘映像，将真正恶意的Mach-O二进制以点号开头的Unix隐藏文件形式（`/Volumes/DeepSeek/.DeepSeek`）藏匿于磁盘卷内（用户在Finder挂载窗口默认看不到隐藏主程序，仅看到伪装引导入口）；一旦触发执行，内联`osascript -e`脚本即自动枚举`list disks`定位包含`DeepSeek`字样的挂载卷，调用`do shell script`将隐藏的`.DeepSeek`拷贝至`/tmp/.DeepSeek`、执行`xattr -c`一键清空所有quarantine隔离扩展属性、赋予`chmod +x`执行权后直接拉起窃密进程。

## 2. 端侧交互行为链（4 阶段）
1. 借AI大模型热度在搜索与社交渠道分发伪装官方桌面版的`DeepSeek` DMG磁盘映像诱导Mac用户挂载运行 → 2. 触发`osascript -e`内联AppleScript自动执行`list disks`枚举所有挂载卷，精准定位`/Volumes/<DeepSeek卷>/.DeepSeek`点前缀隐藏载荷 → 3. 依次调用`do shell script`将该隐藏二进制静默复制为`/tmp/.DeepSeek`，并执行`xattr -c`彻底抹除Gatekeeper隔离扩展属性 → 4. 执行`chmod +x`直接静默启动AMOS窃密核心，弹出伪造密码框骗取本机口令并打包回传浏览器、钥匙串与加密钱包资产

## 3. 权威披露原话与界面诱骗信号
> Picus Security在ATT&CK T1059规程案例中披露，假冒DeepSeek的macOS安装器利用osascript枚举包含“DeepSeek”的挂载磁盘卷，将卷内隐藏文件.DeepSeek拷贝至/tmp/.DeepSeek后执行xattr -c清除quarantine属性并赋权启动AMOS窃密木马。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层重点扫描挂载DMG卷内以`.`开头的隐藏Mach-O可执行文件（`/Volumes/*/.*`），并对`osascript`子进程执行`cp /Volumes/*/.* /tmp/.* && xattr -c`的标准四步拆盾流水线实施毫秒级阻断。

## 5. 权威一手信源
- [Procedure Examples of T1059 Command and Scripting Interpreter: Fake DeepSeek DMG osascript & xattr -c AMOS Chain - Picus Security](https://www.picussecurity.com/resource/blog/t1059-command-and-scripting-procedure-examples)
