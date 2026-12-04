---
title: "[总览] APT 典型链条、诱导话术与手法孵化清单"
category: "APT攻击"
schema_version: v2.2
status: active
tags:
  - APT总览
  - 手法孵化池
  - 3B-Agent话术库
---

# [总览] APT 典型链条、诱导话术与手法孵化清单

> **架构定位（SCHEMA v2.2）**：
> 1. **统一命名**：凡涉及 APT 组织或国家级/商业间谍定向攻击的实案，文件前缀统一命名为 `[APT] <事件名>.md`。
> 2. **物理不冲突原则**：能明确归入现有 4 类手法（金融欺诈 / 高危权限诱导 / 密码框诱导 / ClickFix 命令诱导）的 APT 实案，仍保留在对应手法目录中，并在此处通过双链统一索引。
> 3. **手法孵化收容池**：本目录 `[APT攻击] APT Campaigns/` 专门收容**现有 4 类手法覆盖不全的 APT 攻击**（如零点击/1-Click 漏洞利用链、长周期猎头/智库约稿投毒、水坑挂马等）。定期审核池中案例，当某类手法积累至 **≥10–15 篇典型实案** 且具备独立端侧检测范式时，正式孵化晋升为新的顶层手法目录。

## 一、本目录收容的 APT 实案（待孵化新手法池）

- [[[APT] Paragon Graphite借WhatsApp群组恶意PDF与iMessage零点击间谍软件]]
- [[[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件]]
- [[[APT] TriangleDB（Operation Triangulation）iMessage零点击内存级iOS间谍框架]]

## 二、分散在现有 4 大手法目录中的 `[APT]` 实案双链索引

### [ClickFix命令诱导] ClickFix Command Lure（1 篇）
- [[[APT] 朝鲜BlueNoroff假冒Zoom深度伪造音频故障与ClickFix入侵Web3案]]

### [ClickFix命令诱导] ClickFix Inducement（3 篇）
- [[[APT] Lumma_Stealer假破解软件与Fake_CAPTCHA大面积窃密集群]]
- [[[APT] 朝鲜APT虚假面试与仿冒会议软件命令执行诱骗]]
- [[[APT] 浏览器FakeCAPTCHA与FileFix与CrashFix命令诱导]]

### [高危权限诱导] High-Privilege Lure（4 篇）
- [[[APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件]]
- [[[APT] LianSpy 伪装支付宝与系统服务滥用Yandex Disk截屏窃密Android间谍软件]]
- [[[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索]]
- [[[APT] ValleyRAT（Winos 4.0 银狐）假税务稽查与单字节篡改签名内核Rootkit]]

### [高危权限诱导] Permission Inducement（2 篇）
- [[[APT] 酒店与客机恶意WiFi强制门户劫持CaptiveCrunch伪更新与设备码钓鱼]]
- [[[APT] 银狐SilverFox与ValleyRAT假税务稽查与仿冒办公软件财务U盾盗刷]]

## 三、候选新手法目录孵化观察表（定期审核）

| 候选手法方向 | 代表机制与载体 | 端侧核心检测组件 | 当前收容数 | 晋升阈值与状态 |
| :--- | :--- | :--- | :---: | :--- |
| **零点击 / 1-Click 漏洞静默投递** | iMessage / WhatsApp 恶意 PDF、本地媒体诱饵 1-Click 链接、内存植入物 | HSDR（进程崩溃重启/异常提权外连）+ SG（间谍基础设施拦截） | 3 | 观察孵化中（目标 ≥10 篇） |
| **长周期养号与定向武器化载体** | 假猎头编程测试（Dream Job）、智库约稿、军政公文 `.lnk`/`.iso`/CHM、水坑挂马 | 3B Agent（长周期对话意图识别）+ HSDR（文档派生脚本拦截） | 待扩充 | 已排入 Hop 27+ 采集队列 |
| **云身份与加密通讯接管（Device Code / Linked Device）** | OAuth 设备码钓鱼、Signal/WhatsApp 绑定设备二维码劫持 | page-tagger + 3B Agent（跨端扫码/授权码提示拦截） | 暂归密码框诱导 | 视规模评估是否独立拆分 |

## 四、APT 高阶定向诱导话术图谱（供 3B Agent 微调与提示词锚点）

- **朝鲜系（Lazarus / BlueNoroff / Kimsuky / APT37）**：高薪 Web3/开发岗猎头面试发带毒代码库（Contagious Interview / Dream Job）、深度伪造高管 Zoom 会议音频/SDK 故障（ClickFix）、智库/记者约稿问卷、伪装韩国手机安全/文件管理工具上架商店。
- **东欧/俄语系（APT28 / APT29 / ColdRiver）**：外交酒会与使馆通知 PDF 诱饵、微软 OAuth Device Code 远程授权码诱导、Signal/WhatsApp “安全核验”绑定恶意附属设备二维码。
- **南亚系（SideWinder / Transparent Tribe / Patchwork）**：军政/国防/外交涉密公文下载（伪造 RTF/LNK/恶意宏）、假冒女性社交账号长期恋爱养号诱装山寨聊天 APK（蜜罐钓鱼）。
- **华语/亚太定向财务黑产（银狐 / ValleyRAT）**：冒充税务机关“税务稽查抽查”PDF、财务对账单、SEO 仿冒 WPS/搜狗/企微安装包并加载单字节篡改签名脆弱内核驱动。
