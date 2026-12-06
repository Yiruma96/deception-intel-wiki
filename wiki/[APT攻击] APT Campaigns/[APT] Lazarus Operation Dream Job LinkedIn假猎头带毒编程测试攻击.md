---
title: "[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2019–2026"
region: "欧美及全球航空航天、国防与科技/加密企业"
target_os: "Windows / macOS"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 3
tags:
  - APT档案
  - APT攻击
  - "Hop 27A"
---

# [APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2019–2026 ｜ **主要波及地区**：欧美及全球航空航天、国防与科技/加密企业 ｜ **目标端侧**：Windows / macOS ｜ **关联组织/家族**：Lazarus Group

## 一、事件核心摘要

ESET 与 Check Point 长期追踪的 Lazarus 旗舰社工行动 Operation Dream Job：在 LinkedIn 伪装 Collins Aerospace、General Dynamics 等知名国防/科技公司 HR，经数周沟通养熟后发送加密压缩包、带毒编程测试或木马化 PDF 阅读器（`SecurityPDF`），前台展示薪资单、后台植入 BlindingCan/LightlessCan 后门。

## 二、4 阶段端侧诱骗与交互行为链

- 1. LinkedIn 假猎头建联：冒充知名国防/科技企业招聘官主动私信高价值工程师。
- 2. 数周养熟导流私域：围绕高薪岗位深入交流，引导转至个人邮箱或 OneDrive 接收职位材料。
- 3. 投递加密包/带毒编程题：发送加密 RAR/ZIP、恶意 LNK、带毒编程测试或假 PDF 阅读器，以“询问密码”确认受害者打开。
- 4. 静默驻留与销毁账号：前台打开正常薪资 PDF 掩饰，后台植入后门窃密并随即注销假 LinkedIn 账号。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装品牌：Collins Aerospace、General Dynamics、Enveil；载荷：`SecurityPDF`、BlindingCan、LightlessCan。

## 四、一手权威报告逐字原话

> what is the password?

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别 LinkedIn 猎头转私域发加密压缩包/带密码评估程序的长周期社工模式；HSDR: 拦截解压后 LNK/PDF 阅读器派生隐蔽后门。

## 六、一手权威信源

- [Operation In(ter)ception: Aerospace and military companies in the crosshairs of cyberspies - ESET](https://www.welivesecurity.com/2020/06/17/operation-interception-aerospace-military-companies-cyberspies/)
- [Lazarus luring employees with trojanized coding challenges - ESET](https://www.welivesecurity.com/en/eset-research/lazarus-luring-employees-trojanized-coding-challenges-case-spanish-aerospace-company/)
- [Shattering the Dream: When a Job Offer Becomes a Zero-Day Attack - Check Point](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202607_Lazarus_DPRK_MultiOS_GitPostCheckoutHook_3OS_SH_a129de4f|APT 2026-07 朝鲜 Lazarus 组织三平台通吃恶意 Git Hook malicious_post-checkout.sh（一行 git checkout 同时收割 macOS/Linux/Windows 开发者实样）]]（`a129de4fd4f1` · `Cross-Platform` · 本地实样已落盘）
- [[samples/[sample] APT_202607_Lazarus_DPRK_Stage2Payload_BufferAsyncLoader_JS_a3f41333|APT 2026-07 朝鲜 Lazarus 组织二阶段 Node.js 异步加载器 stage2_payload.js（精准衔接第 46 波 stage3_load.js 的完整多阶段链实样）]]（`a3f413338c28` · `Cross-Platform` · 本地实样已落盘）
- [[samples/[sample] APT_202607_Lazarus_DPRK_Stage3Load_DetachedNodeSpawner_JS_683a1607|APT 2026-07 朝鲜 Lazarus 组织三阶段 Node.js 脱离启动器 stage3_load.js（detached:true 无痕后台进程派生实样）]]（`683a1607808f` · `Cross-Platform` · 本地实样已落盘）
- [[samples/[sample] APT_202611_Lazarus_DPRK_NodeJS_BotChk_Obfuscated_JS_45c094b7|APT 2026-11 朝鲜 Lazarus 组织 Node.js 定向渗透模块 botchk.js（49.8 KB 字符串数组移位混淆实样）]]（`45c094b760d9` · `Cross-Platform` · 本地实样已落盘）
- [[[sample] APT_NukeSped_CoinbaseCareers_fe336a03]] — 真实 Objective-See `NukeSped.zip` 实测样本（`Coinbase_online_careers_2022_07.pdf_`，`fe336a032b56`），朝鲜 Lazarus 延续 Operation Dream Job 经典路线，以假 Coinbase 招聘职位描述 `.pdf_` 伪装 Universal Fat 可执行后门，内嵌真实 PDF 元数据掩护并建立持久化控制。
