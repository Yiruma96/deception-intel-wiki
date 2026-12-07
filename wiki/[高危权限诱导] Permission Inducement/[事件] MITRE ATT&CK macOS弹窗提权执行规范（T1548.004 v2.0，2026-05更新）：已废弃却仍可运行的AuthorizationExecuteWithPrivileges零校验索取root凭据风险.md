# [事件] MITRE ATT&CK macOS弹窗提权执行规范（T1548.004 v2.0，2026-05更新）：已废弃却仍可运行的AuthorizationExecuteWithPrivileges零校验索取root凭据风险

- **追踪批次**：`Hop-164B`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新企业子技术规范T1548.004 v2.0（Elevated Execution with Prompt）揭露macOS中虽已废弃但仍在最新版本完整可用的AuthorizationExecuteWithPrivileges API——拉起原生管理员密码弹窗却对请求程序来源与完整性零校验，极易被假安装器与恶意软件伪装提权（M2+M4）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Abuse Elevation Control Mechanism: Elevated Execution with Prompt (T1548.004, v2.0)》（2026年5月12日更新）：macOS的`AuthorizationExecuteWithPrivileges` API原用于方便安装器或更新器一键弹出系统凭据框以获取root权限，但该接口**完全不校验请求提权程序的来源信誉或代码完整性**，甚至可能加载全局可写文件并以root身份执行。尽管Apple早已宣布废弃，但其在最新macOS版本中依然完整可用，导致大量假安装器与广告/窃密木马结合Masquerading名称图标伪装直接调用该API拉起真系统密码框，利用用户对“安装软件输密码”的肌肉记忆轻松获取root权限并植入持久化。

## 2. 端侧四阶段交互链

1. 攻击者将恶意二进制伪装为正规软件安装器或系统更新工具，在二进制中链接已废弃的`AuthorizationExecuteWithPrivileges` API → 2. 受害者运行假安装器后，系统直接弹出原生管理员密码授权框，界面缺乏对调用者可信来源与完整性的严格校验 → 3. 受害者在安装语境下输入管理员密码确认授权 → 4. 恶意程序立即获得root执行权，静默植入系统级持久化守护进程或篡改安全配置

## 3. 核心要点提炼

> 已废弃却仍可用的`AuthorizationExecuteWithPrivileges`允许未经完整性校验的恶意程序直接唤起原生root密码框，是M4原生提权弹窗诱骗的经典遗留后门。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧SG应在Mach-O静态扫描中对非老旧白名单却导入`AuthorizationExecuteWithPrivileges`符号的新发行应用直接标高危；HSDR需拦截未公证/临时签名进程通过该废弃API发起提权弹窗，并由3B Agent提示用户该应用正使用已废弃的不安全提权接口。

## 5. 一手验证来源

- [Abuse Elevation Control Mechanism: Elevated Execution with Prompt, Sub-technique T1548.004 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1548/004/)
