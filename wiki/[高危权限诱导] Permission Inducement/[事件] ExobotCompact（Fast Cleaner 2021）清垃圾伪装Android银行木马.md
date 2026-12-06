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
- [[samples/[sample] Android_Hiddad_DrSecurity_92Perms_EnalbeTypo_062ac669|[sample] Android_Hiddad_DrSecurity_92Perms_EnalbeTypo_062ac669（Hiddad假杀毒Dr. Security：92项权限+故意拼错enalbe绕关键词+BatteryOptimizeService自动强停抗卸载）]]（`sha256:062ac6690234` · 本地实样已落盘）
- [[samples/[sample] Android_Solid_EasyCleaner_91Perms_IgnorePrivacyWarning_1125a27a|[sample] Android_Solid_EasyCleaner_91Perms_IgnorePrivacyWarning_1125a27a（Solid清理木马Easy Cleaner：91项权限+伪Google证书+明文教唆忽略隐私警告+1秒延迟手势遮罩+500ms强轮询）]]（`sha256:1125a27a28b2` · 本地实样已落盘）
- [[samples/[sample] Android_Solid_94PermSmartSecurityLeakDr_1e371993|[sample] Android_Solid_94PermSmartSecurityLeakDr_1e371993（Solid 94权限伪Google签名清理簇Smart Security：说明文穿帮自称Dr. Security+手指动画遮罩+500ms轮询）]]（`sha256:1e37199321e9` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Xavier_80PctSocialProofOverlay_245cab2f|[sample] Android_Xavier_80PctSocialProofOverlay_245cab2f（Xavier清理木马Master Cleanner：90%黑底图文遮罩+从众话术80%用户已开启诱导全窗口监控）]]（`sha256:245cab2f38c5` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Helper_176PermRecordHigh_CNEuphemism_a860621c|[sample] Android_Helper_176PermRecordHigh_CNEuphemism_a860621c（全库最高176权限样本Helper/firewey：中文资源将无障碍漂白为开启辅助权限+CleanMaster探测服务伪装）]]（`sha256:a860621ca11c` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_PowerfulCleaner_NotifA11y_7f55dddc|[sample] Android_PowerfulCleaner_NotifA11y_7f55dddc（Powerful Cleaner Antivirus 32权限双权劫持样本：伪Google Inc.证书+无障碍与通知监听联动）]]（`sha256:7f55dddcfad0` · 本地实样已落盘）
- [[samples/[sample] Android_Hiddad_GuardianAutoForceStop_d57d8523|[sample] Android_Hiddad_GuardianAutoForceStop_d57d8523（Hiddad 91权限伪安全应用Guardian Antivirus：假50%提速手势遮罩+BatteryOptimizeService自点强行停止防卸载）]]（`sha256:d57d8523bf53` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Ewind_IgnorePrivacy500ms_5dc15341|[sample] Android_Ewind_IgnorePrivacy500ms_5dc15341（Ewind 89权限清理木马Easy Cleaner：无障碍说明公然教唆忽略隐私警告+手势遮罩+500ms轮询自动回跳）]]（`sha256:5dc1534162d3` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Xavier_170msOverlaySDK_5a5af9ec|[sample] Android_Xavier_170msOverlaySDK_5a5af9ec（Xavier隐蔽SDK样本Battery Saver：跳系统无障碍170ms后精准叠加全屏Tips遮罩教学并暗藏无标Xavier组件）]]（`sha256:5a5af9ecc5e6` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Solid_10LangIdentityDrift_2f317323|[sample] Android_Solid_10LangIdentityDrift_2f317323（Solid 91权限清理木马：10语种身份漂移Power Cleaner变身ScreenLock+1秒手指动画遮罩+强行停止防卸载）]]（`sha256:2f3173239634` · 本地APK与审计目录已落盘）

- [`[sample] Exobot_com.bypressfo_a93d66a1.md`](./samples/%5Bsample%5D%20Exobot_com.bypressfo_a93d66a1.md) — 原生壳 `libURisRK.so` + 真机破壳 UTG 双证（163 KB 熵 7.9989 密文 + 仿冒奥地利 BAWAG 银行安全盾 + 电池优化前置 + `Enable service` 横幅 + `RELAUNCHED_LURE_DIALOG` 死循环）
