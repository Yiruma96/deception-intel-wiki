---
title: "[事件] 印度银行钓鱼集群投递Elibomi、FakeReward与AxBanker诱导抢占默认短信应用并经无障碍自动连点放行权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2022-11"
hop: "Hop-108A"
ui_self_check: "伪装银行积分兑换或高额返利的侧载应用启动后立即弹出“设为默认短信应用”系统框，并在获得无障碍权限后按预设关键词序列全自动连点“Allow/Yes/Accept”放行未知来源安装。"
---

# [事件] 印度银行钓鱼集群投递Elibomi、FakeReward与AxBanker诱导抢占默认短信应用并经无障碍自动连点放行权限案

## 0. §四.4 界面诱骗一句话自检
> 伪装银行积分兑换或高额返利的侧载应用启动后立即弹出“设为默认短信应用”系统框，并在获得无障碍权限后按预设关键词序列全自动连点“Allow/Yes/Accept”放行未知来源安装。

## 1. 事件摘要与核心载体
Trend Micro 披露针对印度多家主流银行客户的大规模移动钓鱼行动，重点拆解了演进版 `Elibomi` 以及新发现的 `FakeReward`、`AxBanker` 三款银行木马。攻击者通过伪造银行信用卡积分清零兑换页面诱导下载 APK；木马运行后一方面直接拉起角色切换弹窗要求取代系统原生短信成为默认短信处理应用（`Default SMS app`）以独占拦截银行 2FA 验证码，另一方面内置 `STARTSMSSEQUENCE` 与 `REQUESTINSTALLPERMISSION` 自动化点击脚本，一旦用户被诱骗开启无障碍服务，即按 `yes|ok|accept|allow` 按钮文本规则连续自动点击确认框，静默完成默认短信接管、撤回权限阻断与未知来源子包安装。

## 2. 端侧交互行为链（4 阶段）
1. **L0 银行积分奖励钓鱼页引流**：发送短信链接导向高仿印度商业银行积分兑现门户，诱导下载安装“积分助手”APK。
2. **L1 默认短信角色与无障碍双重索权**：应用首屏请求设为默认短信应用（`ROLE_SMS`），或引导开启“积分安全校验”无障碍服务。
3. **L2–L3 脚本化多轮自动点击放行**：无障碍模块执行 `STARTSMSSEQUENCE` 与 `REQUESTINSTALLPERMISSION` 指令，自动匹配屏幕上含 `yes|ok|accept|allow` 字样的系统按钮完成四连击确认。
4. **L4 双向控制默认短信与OTP洗劫**：按 C2 指令随时切换或撤销默认短信状态（`REVOKEDEFAULTSMS`），无感截留银行交易 OTP 并伪造卡号/PIN 输入表单盗刷。

## 3. 权威披露原话与界面诱骗信号
> 逆向指令集清晰展示了 Elibomi 等木马如何将默认短信角色抢占与无障碍规则引擎结合，通过匹配 yes、ok、accept、allow 等确认词自动连点系统权限弹窗与未知来源安装开关。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测 APK 硬编码 `STARTSMSSEQUENCE`、`REVOKEDEFAULTSMS` 等控制指令及针对系统权限确认框按钮词表的批量匹配逻辑。
- **page-tagger（页面打标）**：识别积分返利/客服核验类应用请求接管 `ROLE_SMS` 默认短信角色的高危错配。
- **HSDR + 3B Agent**：阻断任何 `AccessibilityAction.ACTION_click` 作用于系统角色变更对话框（`RoleController`）与未知来源安装授权页。

## 5. 权威一手信源
- [Massive Phishing Campaigns Target India Banks' Clients with Elibomi, FakeReward & AxBanker Default SMS Hijacking - Trend Micro](https://www.trendmicro.com/en_us/research/22/k/massive-phishing-campaigns-target-india-banks-clients.html)
