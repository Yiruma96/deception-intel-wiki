---
title: "[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2016–2024"
region: "黎巴嫩及中东政府机构、技术服务商与企业"
target_os: "Windows"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27B"
---

# [APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2016–2024 ｜ **主要波及地区**：黎巴嫩及中东政府机构、技术服务商与企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：OilRig / APT34（伊朗背景）

## 一、事件核心摘要

Check Point 与 Unit 42 披露伊朗 APT34 持续通过 LinkedIn 私信冒充 IT 咨询公司（如 Ntiva）投递含恶意宏的职位说明文档（`Job-Details.doc`），或劫持政府邮箱发信；恶意宏先检测是否连接鼠标以反沙箱，再释放 SideTwist / QUADAGENT 后门经 DNS 隧道潜伏。

## 二、4 阶段端侧诱骗与交互行为链

- 1. LinkedIn 招聘/被盗政务邮箱触达：定向向中东技术/政府目标投递职位说明或公务 Word 文档。
- 2. 诱导点击“启用宏/内容”：文档展示正常岗位说明，提示启用内容以查看完整薪资与流程。
- 3. 硬件特征反沙箱校验：恶意宏检测主机鼠标活动等真实终端环境，确认非沙箱后释放载荷。
- 4. DNS 隧道隐蔽控守：部署 SideTwist 或 QUADAGENT 建立 DNS 隧道持久化与凭据窃取。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 诱饵文档：`Job-Details.doc`（MD5: `6615c410b8d7411ed14946635947325e`）；载荷：SideTwist、QUADAGENT。

## 四、一手权威报告逐字原话

> Starting with the DNSpionage campaign back in 2018, APT34 has been observed targeting individuals through the use of booby-trapped job opportunity documents, delivered directly to the selected targets via LinkedIn messages.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截来自 LinkedIn/外网下载的 Office 宏文档释放可执行载荷并触发高频异常 DNS 隧道查询。

## 六、一手权威信源

- [Iran's APT34 Returns with an Updated Arsenal - Check Point Research](https://research.checkpoint.com/2021/irans-apt34-returns-with-an-updated-arsenal/)
- [OilRig Targets Technology Service Provider and Government Agency with QUADAGENT - Unit 42](https://unit42.paloaltonetworks.com/unit42-oilrig-targets-technology-service-provider-government-agency-quadagent/)
