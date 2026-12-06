---
title: "[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密"
schema_version: "2.2"
hop: "Hop-32B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "南亚/军政机构"
date: "2024-06"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密

## 1. 事件摘要与核心载体
DoNot Team（APT-C-35）长期聚焦南亚军政与外交人员，投递伪造军官履历或政务简报的 RTF 文档，结合地理围栏（Geofencing）校验仅向目标区域 IP 下发远程模板载荷，降低被外部安全沙箱捕获的概率。

## 2. 端侧交互行为链（4 阶段）
1. 向目标机构投递主题贴合内部人事或防务简报的 RTF 诱饵文档 → 2. 打开文档后静默请求远端模板服务器并校验受害者网络归属地 → 3. 命中目标地理围栏后拉取恶意模块落地执行 → 4. 持续搜集涉密办公文件与系统配置信息回传。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字文档正文（以军官履历与防务通知为诱饵）。

## 4. 3B Agent 端侧防御与检测要点
阻断办公软件从外部不可信域名自动加载远程模板；端侧监控文档阅读进程发起异常外联并释放动态链接库的行为。

## 5. 权威一手信源
- [Cyderes: Tracking DoNot (APT-C-35) Military Intrusion](https://www.cyderes.com/howler-cell/tracking-donot-apt-c-35-bangladesh-military-intrusion)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202406_DoNot_APTC35_BangladeshAirForce_VSAT_OLE2Macro_DOC_a70af59c|APT 2024-06 南亚 DoNot（APT-C-35，首次入库组织）孟加拉空军卫星通信诱饵 PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc 实样]]（`a70af59cce28` · `Windows` · 本地实样已落盘）
- [[[sample] APT_DoNot_AndroidSysOnPauseHide_fde7ca90]] — 南亚 **DoNot Team（APT-C-35）** 安卓实测样本（`com.androidsys.app`，`Android Sys`），将应用名、无障碍标签与说明三者全部硬绑定为 `Android Sys` 冒充系统组件，冷启动单按钮直跳设置页，并在 `onPause`/`onBackPressed` 瞬间禁用桌面启动图标抹去存在痕迹。
