---
title: "[事件] Nexus安卓僵尸网络租赁平台覆盖450款金融应用凭证盗窃"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2023-03"
tactics: ["Credential Access", "Collection"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] Nexus安卓僵尸网络租赁平台覆盖450款金融应用凭证盗窃

## 1. 事件摘要与核心载体
Cleafy 披露的恶意软件即服务（MaaS）安卓僵尸网络 Nexus（月租约 3,000 美元）内置针对全球 450 款银行与加密应用的钓鱼覆盖模板，具备双因素验证码窃取、短信拦截及账户余额自动查询能力。

## 2. 端侧交互行为链（4 阶段）
1. 黑产租户通过侧载钓鱼页或仿冒应用分发 Nexus 载荷 → 2. 诱导受害者授予无障碍服务权限实现全屏接管与自保 → 3. 在受害者打开金融应用时动态加载对应高仿覆盖界面套取账密 → 4. 同步截取短信与认证器动态口令完成资金盗转。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字社工文案（依赖仿冒金融应用覆盖层与系统更新弹窗）。

## 4. 3B Agent 端侧防御与检测要点
端侧开启金融应用防录屏与防悬浮窗覆盖保护；3B Agent 识别非系统应用通过无障碍读取认证器（Authenticator）界面文本的行为并立即阻断。

## 5. 权威一手信源
- [Cleafy Labs: Nexus - A New Android Botnet](https://www.cleafy.com/cleafy-labs/nexus-a-new-android-botnet)
