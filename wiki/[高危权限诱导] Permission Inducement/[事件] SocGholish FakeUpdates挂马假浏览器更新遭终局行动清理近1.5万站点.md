---
title: "[事件] SocGholish FakeUpdates挂马假浏览器更新遭终局行动清理近1.5万站点"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/1.5万被黑站"
date: "2026-06"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] SocGholish FakeUpdates挂马假浏览器更新遭终局行动清理近1.5万站点

## 1. 事件摘要与核心载体
Proofpoint 与 Trend Micro 披露，长期作为勒索软件（含 RansomHub）核心初始访问入口的 SocGholish（FakeUpdates）在数千被入侵合法网站注入假 Chrome/Edge 更新弹窗诱导运行 ZIP 内 JS 脚本；2026 年 6 月 Operation Endgame 一举摧毁 100+ 服务器并修复 14,971 个被黑站点。

## 2. 端侧交互行为链（4 阶段）
1. 访客正常浏览被植入恶意脚本的合法网站，经 Keitaro TDS 筛选后弹出全屏假浏览器更新提示 → 2. 诱导下载并双击运行伪装更新包的 ZIP 内 JavaScript 文件 → 3. 借 WMI 与系统命令侦察企业内网与域环境 → 4. 向勒索软件团伙交付初始访问权并投递后门。

## 3. 权威披露原话与诱骗信号
> The action took down over 100 servers and domains worldwide, and 14,971 websites were remediated

## 4. 3B Agent 端侧防御与检测要点
全局将 `.js`/`.jse` 文件默认打开方式改为记事本以彻底阻断双击脚本执行；浏览器更新严禁通过第三方网页弹窗下载。

## 5. 权威一手信源
- [Proofpoint: Operation Endgame Disrupts SocGholish](https://www.proofpoint.com/us/blog/threat-insight/sayonara-socgholish-operation-endgame-disrupts-major-cybercrime-operation)
- [Trend Micro: SocGholish Intrusion Techniques](https://www.trendmicro.com/ja_jp/research/25/c/socgholishs-intrusion-techniques-facilitate-distribution-of-rans.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202603_SocGholish_FakeUpdates_OSWin_DynamicScriptInject_qwzx_JS_b151cd35|Web 2026-03 SocGholish（FakeUpdates）被黑站点注入载荷（259 字节 OS:Win 标识 + var qwzx=true 动态拉取 dedicatedservicesusa[.]com 假浏览器更新实样）]]（`2026-03-02` | `Web` | `b151cd35a8aa`）
