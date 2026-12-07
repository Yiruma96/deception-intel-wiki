# Lookout追踪GravityRAT假防务招聘门户（2026-11）：高仿Google Play按钮诱导侧载GlobalRecruiters间谍App链

- **追踪批次**：`Hop-189A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 国际防务领域
- **披露/更新时间**：2026-11-17
- **§0 准入自检**：具备完整App/界面诱骗环节（假防务招聘门户recruitersglobal[.]net以Airbus/BAE/Lockheed等背书与高仿Google Play按钮诱导侧载GlobalRecruiters.apk，借简历制作功能掩护索取监控权限），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Lookout于2026年11月披露针对防务与军工从业人员的GravityRAT移动端定向间谍活动（归因于SpaceCobra/Cosmic Leopard）。过去12个月内Lookout在印度14台设备上检出该载荷。攻击者搭建多个高仿招聘机构与商业工具的单页网站（如`recruitersglobal[.]net`），以“Global Recruiter”名义提供自动简历制作与跨国防务企业内推服务，页面罗列Airbus SE、BAE Systems PLC、Thales、Lockheed Martin等巨头标志、虚假用户评价、信任徽章与高仿Google Play下载按钮，诱导受害者侧载恶意APK`GlobalRecruiters.apk`（`com.resumee.resumebuilder`）实施跨平台情报窃取。

## 2. 端侧四阶段交互链

1. **定向防务招聘诱饵门户**：目标人员访问高仿国际防务猎头门户`recruitersglobal[.]net`，页面以知名航空防务企业徽标、虚假评分和信任标识建立职业背书。
2. **高仿Google Play按钮诱导侧载**：受害者点击页面中酷似Google Play官方跳转样式的下载按钮，实际直接从站点下载并侧载`GlobalRecruiters.apk`（`com.resumee.resumebuilder`）。
3. **简历工具界面掩护权限索取**：安装后以“导入履历文件、同步联系人和接收面试通知”为由，引导受害者授予存储、通讯录、通话/短信及后台运行等高危隐私权限。
4. **持续定向情报回传**：GravityRAT在后台静默采集敏感文档、媒体文件、通信记录与设备标识，持续回传攻击者基础设施，构成面向防务人员的长期监控。

## 3. 核心要点提炼

- 高度精准的职业场景社工包装（高薪海外防务岗位+自动简历生成器），针对高价值人群的心理弱点突破安全警惕。
- 利用“高仿Google Play按钮+虚假用户评论+信任徽章”的网页视觉欺骗，将高危APK直接侧载伪装成正规商店安装流程。
- GravityRAT已形成覆盖Android、Windows与macOS的跨平台间谍框架，具备长期潜伏与定向升级能力。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对从浏览器直接下载、未经过官方商店签名校验却冒充招聘/办公工具的APK发出高危侧载告警，重点核查`com.resumee.resumebuilder`等未知签名包。
- **HSDR（端侧行为检测）**：监控轻量级“简历制作”类侧载App在后台批量枚举设备文档、压缩外发敏感文件与通讯录的越权行为链。
- **page-tagger（界面语义识别）**：识别落地页中的“伪Google Play下载按钮”与直接指向`.apk`直链的DOM/视觉不匹配特征，以及App内过度索取全盘存储与通信权限的诱导弹窗。
- **3B Agent（端侧智能决策）**：当浏览器下载来源域名非官方应用商店且页面包含仿冒商店徽章时，在安装确认前主动提示“该应用并非来自官方应用市场，存在定向窃密风险”。

## 5. 一手验证来源

- [GravityRAT Mobile Cyber-Campaign Targets Defense Personnel - Lookout](https://www.lookout.com/threat-intelligence/article/gravityrat-spyware)
