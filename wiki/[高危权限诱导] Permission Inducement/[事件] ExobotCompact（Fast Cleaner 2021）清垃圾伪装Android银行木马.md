---
title: "[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2021–2024"
region: "欧美多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：欧美多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Exobot / Octo 演化谱系

## 一、事件核心摘要

ThreatFabric 追踪到由 ExobotCompact 演进而来的 ODF 银行木马，曾伪装为 `Fast Cleaner 2021` 上架应用商店绕过静态审查，动态拉取二阶段载荷并启用黑屏遮罩执行本机欺诈。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 上架商店伪装清理工具：以 `Fast Cleaner 2021` 等工具上架，初始包体干净以通过商店审核。
- 2. 假更新下载二阶段载荷：运行后提示“需要更新组件”，诱导下载并安装恶意主模块。
- 3. 启用设备上欺诈（ODF）：获取无障碍与 MediaProjection 权限后开启黑屏遮罩与静音模式。
- 4. 远程接管资金操作：攻击者实时查看并点击受害者手机界面完成网银转账。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型伪装应用：`Fast Cleaner 2021`；演化关联：ExobotCompact → Octo ODF 体系。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截工具类应用请求 `REQUEST_INSTALL_PACKAGES` 下载外部更新 APK，并监控黑屏悬浮窗。

## 五、一手权威信源

- [Octo: New ODF Banking Trojan (ExobotCompact lineage) - ThreatFabric](https://www.threatfabric.com/blogs/octo-new-odf-banking-trojan)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Exobot_com.bypressfo_a93d66a1.md`](./samples/%5Bsample%5D%20Exobot_com.bypressfo_a93d66a1.md) — 原生壳 `libURisRK.so` + 真机破壳 UTG 双证（163 KB 熵 7.9989 密文 + 仿冒奥地利 BAWAG 银行安全盾 + 电池优化前置 + `Enable service` 横幅 + `RELAUNCHED_LURE_DIALOG` 死循环）
