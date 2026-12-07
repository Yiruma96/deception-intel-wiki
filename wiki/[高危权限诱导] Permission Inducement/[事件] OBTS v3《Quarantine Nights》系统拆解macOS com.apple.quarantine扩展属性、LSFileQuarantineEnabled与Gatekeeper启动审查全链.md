---
title: "[事件] OBTS v3《Quarantine Nights》系统拆解macOS com.apple.quarantine扩展属性、LSFileQuarantineEnabled与Gatekeeper启动审查全链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-08"
hop: "Hop-134B"
ui_self_check: "OBTS v3完整剖析macOS文件隔离（File Quarantine）从下载打标、Info.plist的LSFileQuarantineEnabled委托机制到LaunchServices触发Gatekeeper签名/公证/查杀弹窗的全链路，揭示隔离缺失即令Gatekeeper形同虚设。"
---

# [事件] OBTS v3《Quarantine Nights》系统拆解macOS com.apple.quarantine扩展属性、LSFileQuarantineEnabled与Gatekeeper启动审查全链

## 0. §四.4 界面诱骗一句话自检
> OBTS v3完整剖析macOS文件隔离（File Quarantine）从下载打标、Info.plist的LSFileQuarantineEnabled委托机制到LaunchServices触发Gatekeeper签名/公证/查杀弹窗的全链路，揭示隔离缺失即令Gatekeeper形同虚设。

## 1. 事件摘要与核心载体
Objective by the Sea v3演讲《Quarantine nights》系统梳理了macOS File Quarantine（对标Windows MOTW）与Gatekeeper的底层耦合逻辑：正常情况下沙箱应用下载的外部文件会被自动打上com.apple.quarantine扩展属性（或由应用主动调用xattr/<sys/xattr.h>、亦或在Info.plist中通过LSFileQuarantineEnabled委托系统打标），随后仅当文件经LaunchServices启动且检测到com.apple.quarantine属性时，Gatekeeper才会执行代码签名、公证与恶意软件审查并弹出用户显式确认框；一旦下载工具未设置隔离属性或社工诱导用户在终端剥离xattr，Gatekeeper防线即完全失效。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者引导macOS用户经浏览器或特定第三方非沙箱客户端下载外部恶意载体 → 2. 若下载客户端缺失LSFileQuarantineEnabled或攻击者诱导在Terminal执行xattr剥离com.apple.quarantine属性 → 3. 载荷经LaunchServices或命令行启动时因无隔离标记直接跳过Gatekeeper签名与公证审查 → 4. 恶意二进制零弹窗静默运行并展开凭据窃取

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v3《Quarantine nights》阐明Gatekeeper高度依赖com.apple.quarantine扩展属性触发，一旦隔离标记缺失或被剥离，任意外部下载载荷均可免弹窗直跑。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR不应仅依赖com.apple.quarantine作为恶意拦截前置条件，需对~/Downloads与/tmp目录下所有新落地无隔离标记但无合法Apple公证的可执行文件执行强制复核。

## 5. 权威一手信源
- [Quarantine nights - OBTS v3](https://objectivebythesea.org/v3/talks/OBTS_v3_vMetnew.pdf)
