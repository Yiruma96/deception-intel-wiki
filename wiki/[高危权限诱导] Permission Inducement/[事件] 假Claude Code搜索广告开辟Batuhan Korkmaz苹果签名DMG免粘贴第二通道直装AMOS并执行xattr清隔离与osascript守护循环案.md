---
title: "[事件] 假Claude Code搜索广告开辟Batuhan Korkmaz苹果签名DMG免粘贴第二通道直装AMOS并执行xattr清隔离与osascript守护循环案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球开发者群体"
date: "2026-11"
hop: "Hop-102B"
ui_self_check: "Mac开发者点击伪装Claude Code或Antigravity的广告时即便警惕未向终端粘贴命令，网站也会提供持有真实Apple开发者证书签名的DMG安装器免粘贴直接运行，后台调用xattr -c清除二阶段随机名Mach-O隔离标记并注册每5秒自启的LaunchDaemon循环弹出osascript索密。"
---

# [事件] 假Claude Code搜索广告开辟Batuhan Korkmaz苹果签名DMG免粘贴第二通道直装AMOS并执行xattr清隔离与osascript守护循环案

## 0. §四.4 界面诱骗一句话自检
> Mac开发者点击伪装Claude Code或Antigravity的广告时即便警惕未向终端粘贴命令，网站也会提供持有真实Apple开发者证书签名的DMG安装器免粘贴直接运行，后台调用xattr -c清除二阶段随机名Mach-O隔离标记并注册每5秒自启的LaunchDaemon循环弹出osascript索密。

## 1. 事件摘要与核心载体
Mate Security威胁狩猎团队披露2026年下半年针对Mac开发者的`Claude Code`、`Homebrew`与`Antigravity`恶意广告双轨投递链重大升级：除常规剪贴板命令粘贴（路线02a）外，攻击者专门开辟了无需任何终端粘贴操作的**Apple开发者证书签名DMG直装通道（路线02b）**——如使用真实Developer ID `Batuhan Korkmaz`签名的`macOSRJ.dmg`及`Antigravity.dmg`通过Gatekeeper初检诱导开发者直接双击安装；脚本落地后向每日轮换的新建C2上报`event=stager`、将二阶段Mach-O下载至`/tmp/.<随机名>`并调用`xattr -c`抹除quarantine隔离扩展属性，随即窃取AWS、`gcloud`、Docker凭据、密码管理器与加密钱包，并植入每5秒自动重启防杀且通过`LaunchDaemon`持续拉起`osascript`索密循环的root级后门。

## 2. 端侧交互行为链（4 阶段）
1. 投放仿冒Claude Code与热门开发工具广告，同时部署终端粘贴（02a）与持有`Batuhan Korkmaz`等Apple开发者签名的DMG免粘贴直装包（02b）双轨入口 → 2. 开发者信任签名DMG双击运行后，内置`# MEW_WHISK`加载脚本从单次构建专属新域名拉取隐藏载荷至`/tmp/.<random>` → 3. 自动执行`xattr -c`清除临时目录Mach-O的`com.apple.quarantine`隔离属性直接拉起AMOS窃密核心，搜刮AWS/gcloud/Docker云凭据与钱包 → 4. 注册固定系统服务名的`LaunchDaemon`实现每5秒进程自愈重启，并驱动`osascript`弹窗循环窃取并持久化root权限

## 3. 权威披露原话与界面诱骗信号
> Mate Security实验室报告披露，假Claude Code广告战役除剪贴板投毒外新增了由“Batuhan Korkmaz”等真实Apple开发者ID签名的DMG免粘贴感染路线，自动将载荷拉取至/tmp隐藏文件、调用xattr -c清除quarantine隔离属性，并建立每5秒自启的LaunchDaemon与osascript循环窃取AWS、gcloud及Docker凭据。

## 4. 3B Agent 端侧防御与检测要点
鉴于攻击者为每次构建提前1–2天更换全新C2域名导致IP/域名黑名单失效，端侧HSDR须基于固定行为链拦截：监控新挂载签名DMG向`/tmp/.*`释放隐藏Mach-O、执行`xattr -c`并注册高频自重启`LaunchDaemon`拉起`osascript`的行为组合。

## 5. 权威一手信源
- [Fake Claude Code Ads are Installing AMOS on Macs via Signed DMG Route & xattr -c Quarantine Bypass - Mate Security](https://mate.security/labs/fake-claude-code-ads-are-installing-amos-on-macs)
