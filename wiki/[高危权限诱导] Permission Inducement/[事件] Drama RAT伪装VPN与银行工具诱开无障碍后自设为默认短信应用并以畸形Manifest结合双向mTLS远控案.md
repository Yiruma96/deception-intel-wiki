---
title: "[事件] Drama RAT伪装VPN与银行工具诱开无障碍后自设为默认短信应用并以畸形Manifest结合双向mTLS远控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（2025–2026应急响应实测）"
date: "2026-11"
hop: "Hop-102A"
ui_self_check: "受害者点击即时通讯软件发来的假VPN或假手机银行更新包完成两步式安装并开启无障碍服务后，手机默认短信应用被自动篡改为木马自身，不仅网银界面被叠加钓鱼窗、屏幕与音视频被实时远控，连手机带宽也被并入DDoS僵尸网络。"
---

# [事件] Drama RAT伪装VPN与银行工具诱开无障碍后自设为默认短信应用并以畸形Manifest结合双向mTLS远控案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击即时通讯软件发来的假VPN或假手机银行更新包完成两步式安装并开启无障碍服务后，手机默认短信应用被自动篡改为木马自身，不仅网银界面被叠加钓鱼窗、屏幕与音视频被实时远控，连手机带宽也被并入DDoS僵尸网络。

## 1. 事件摘要与核心载体
Positive Technologies在2025–2026年应急响应与失陷评估总结报告中披露高度武器化的全功能银行远控木马`Drama RAT`：攻击者通过即时通讯软件钓鱼消息将其伪装成VPN客户端、手机银行或系统实用工具，先由首阶段Dropper弹窗诱导用户安装二阶段载荷（故意构造畸形`AndroidManifest.xml`对抗静态解析器）；受害者受界面引导开启Android无障碍服务后，木马立即自动为自身批量批准动态权限、将自身强制设为系统**默认短信应用（Default SMS app）**全面接管收发短信，同时挂载网银钓鱼覆盖层、记录按键、开启实时屏幕远控与摄像头麦克风录制，并通过双向证书认证（mTLS）WebSocket通道接收集中化DDoS攻击与资金盗刷指令。

## 2. 端侧交互行为链（4 阶段）
1. 借即时通讯钓鱼链接投递伪装VPN或银行客户端的Dropper，弹窗诱导用户安装采用畸形`AndroidManifest.xml`抗逆向结构的二阶段包 → 2. 诱导受害者开启Android无障碍服务（Accessibility），随即自动化点击系统弹窗完成多维权限自授 → 3. 自动将自身切换注册为系统默认短信应用（`ROLE_SMS`）独占短信读写控制权，并监听目标银行启动事件弹出高仿覆盖层 → 4. 基于双向mTLS加密WebSocket与CDN回退信道向攻击者开放实时屏幕远控、音视频窃听及受控终端协同DDoS洪泛能力

## 3. 权威披露原话与界面诱骗信号
> Positive Technologies应急响应报告披露，伪装VPN与银行应用的Drama RAT在获授无障碍服务后立即自授附加权限并将自身设为默认短信应用，结合故意构造的畸形AndroidManifest.xml与双向认证TLS WebSocket实现屏幕远控、银行覆盖层钓鱼及DDoS攻击。

## 4. 3B Agent 端侧防御与检测要点
在SG层加固AXML二进制解析器对畸形Chunk头`AndroidManifest.xml`的容错检出，并在HSDR层严防无障碍服务在开启后数秒内自动化触发`RoleManager`默认短信角色切换与屏幕共享投射。

## 5. 权威一手信源
- [Results of Incident Investigation and Compromise Assessment Projects 2025–2026: Drama RAT Analysis - Positive Technologies](https://positechglobal.com/en/research/analytics/results-of-incident-investigation-and-compromise-assessment-projects-2025-2026/)
