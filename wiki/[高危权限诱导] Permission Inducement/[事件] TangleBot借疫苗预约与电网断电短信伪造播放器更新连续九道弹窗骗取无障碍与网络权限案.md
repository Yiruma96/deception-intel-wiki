---
title: "[事件] TangleBot借疫苗预约与电网断电短信伪造播放器更新连续九道弹窗骗取无障碍与网络权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国与加拿大"
date: "2021-09"
hop: "Hop-83B"
ui_self_check: "受害者在点击疫苗加强针或停电通知短信进入的伪造网页弹窗界面时，被媒体播放器版本过旧需立即更新并依次确认九项系统授权以查看公告的话术诱导，连续点击同意授予了未知来源安装、无障碍服务、悬浮窗叠加、录音摄像及网络配置权限。"
---

# [事件] TangleBot借疫苗预约与电网断电短信伪造播放器更新连续九道弹窗骗取无障碍与网络权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在点击疫苗加强针或停电通知短信进入的伪造网页弹窗界面时，被媒体播放器版本过旧需立即更新并依次确认九项系统授权以查看公告的话术诱导，连续点击同意授予了未知来源安装、无障碍服务、悬浮窗叠加、录音摄像及网络配置权限。

## 1. 事件摘要与核心载体
木马TangleBot借疫苗与断电短信诱骗美加用户点击伪造播放器更新提示侧载安装，连续弹出九道权限框骗取无障碍、悬浮窗与网络配置权限实施全屏监听。

## 2. 端侧交互行为链（4 阶段）
1. 群发新冠疫苗预约与水电网停电预警钓鱼短信引流至恶意网页 → 2. 弹出播放器过期提示诱骗下载安卓安装包并允许未知来源安装 → 3. 连续呈现至少九道系统授权对话框骗取无障碍、悬浮窗与设备配置权限 → 4. 覆盖全屏钓鱼窗口窃取金融账户并实时串流麦克风、摄像头与屏幕画面

## 3. 权威披露原话与界面诱骗信号
> Proofpoint analysts counted no less than nine dialogue boxes that users must click prior to the full installation of the malware.

## 4. 3B Agent 端侧防御与检测要点
安全智能体需识别网页端伪造过时插件更新触发的侧载链路，并对安装期连续多轮高危权限弹窗轰炸实施熔断拦截。

## 5. 权威一手信源
- [Mobile Malware: TangleBot Untangled - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/mobile-malware-tanglebot-untangled)
- [TangleBot: New Advanced SMS Malware Targets Mobile Users Across U.S. and Canada - Cloudmark](https://www.cloudmark.com/en/blog/malware/tanglebot-new-advanced-sms-malware-targets-mobile-users-across-us-and-canada-covid-19)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] TangleBot_com.jsfzhkdwok_58a72226.md`](./samples/%5Bsample%5D%20TangleBot_com.jsfzhkdwok_58a72226.md) — 2026 `arm.StubApp` 强加壳 + 真机 UTG 双证（Bootstrap `backdrop:static` + `document.body` 全屏任意点击陷阱 + 土/意双语离线 HTML + 休眠 `YouTube` 图标别名 + 真机首屏零文本密度 OCR 盲区 + 双重通知催权）
