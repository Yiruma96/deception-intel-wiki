---
title: "[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML"
category: 密码框诱导
tags: [密码框诱导, Riltok, Copybara, 欧洲银行木马, 动态品牌替换, 假Play服务崩溃]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML

## 1. 事件与攻击范式概述
欧洲活跃的 **Riltok**（冒充 Aviasales/Leboncoin 分类广告，后台循环弹出假“Google Play Services 已停止”恐吓弹窗）与 **Copybara**（2025 年高发，冒充 BBVA Codigo、My BNL 等银行令牌，运行期用自身应用名与 Base64 图标动态替换本地 HTML 模板中的 Chrome 占位符）共同构成泛欧网银凭据覆盖层窃密主力集群。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_FluBot_Voicemail_WifiMasterPkgHijack_ResetPwd_2c74efb0|Android FluBot 语音信箱 Voicemail（劫持 WiFi 万能钥匙包名 com.snda.wifilocating + 重置锁屏密码实样）]]（`2c74efb0e830`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Cerberus_Bildirim_NFC_A11yOverlay_KasperskyProbe_fe329c93|Android Cerberus 土耳其语通知诱饵 Bildirim（NFC-HCE + 无障碍覆盖层 + 卡巴斯基反杀软探测实样）]]（`fe329c93c8a9`，`Android`，永久落盘验证）
- [[samples/[sample] Android_BankBot_Chrome_11LauncherAliases_NP_202512_e4acebba|Android 2025-12 BankBot 仿 Chrome（11 个伪装桌面入口别名 + 33 权限三高危组件 + NP 加壳实样）]]（`e4acebbaf100`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Copybara_2024CertificatoHYPE_8b6d047c|[sample] Android_Copybara_2024CertificatoHYPE_8b6d047c（2024 Copybara意大利数字银行Certificato HYPE：动态换标HTML+3秒Toast循环+inj_dnlader加载器）]]（`sha256:8b6d047c9a19` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Riltok_AvitoPaySystemSecurity_6e995d68|[sample] Android_Riltok_AvitoPaySystemSecurity_6e995d68（Riltok俄语分类广告支付木马Avito Pay：冷启动秒藏图标+循环俄语系统严重故障弹窗逼开系统安全服务）]]（`sha256:6e995d68c724` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Copybara_2025ISPTokenBank_f717e944|[sample] Android_Copybara_2025ISPTokenBank_f717e944（2025 Copybara意大利联合圣保罗银行ISP Token：运行期动态换标HTML+3秒Toast循环催促）]]（`sha256:f717e9449835` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_BankBot_WillhabenFakeProcess_98f3a0e8|[sample] Android_BankBot_WillhabenFakeProcess_98f3a0e8（BankBot奥地利分类广告马甲Willhaben：假Google Play停止崩溃框+伪造com.googleplay进程名）]]（`sha256:98f3a0e89f6d` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Copybara_2025MyPosteRuntimeSwap_61d38064|[sample] Android_Copybara_2025MyPosteRuntimeSwap_61d38064（2025 Copybara意大利邮政银行My Poste：运行期动态replace替换Chrome教程与appiconhere图标）]]（`sha256:61d380641598` · 本地APK与审计目录已落盘）
- [[[sample] Riltok_AviasalesPlayStopped_0497b600]] — Pool-02 实测 **Riltok** 银行木马（`com.aviasalea`，`Aviasales`），后台定时器反复拉起不可取消的“Google Play 服务已停止，请在菜单中自行启用”假崩溃框，诱开零描述的 `Google Services` 无障碍与 `Play Market` 设备管理器，甚至将弹窗进程名伪造成 `com.googleplay.acti...`。
- [[[sample] Riltok_LeboncoinPlayStopped_e3f77ff0]] — 面向法国用户的 **Riltok** 变体（`com.pandar`，`Leboncoin` 二手交易外壳），由常驻服务 `StDlgSrs` 反复弹出假 Google Play Services 崩溃框，获权即回馈“Google Services 已成功启用”把用户踢回桌面并自动代点防撤权。
- [[[sample] Copybara_BBVACodigoBase64Icon_bdae3cc9]] — 2025 年 Pool-02 实测西班牙银行令牌 **Copybara** 样本（`BBVA Codigo`），HTML 源码藏有 `Chrome Update` 占位符与 `appiconhere` 插槽，运行期动态替换为 `BBVA Codigo` 及 Base64 图标，以西语“系统病毒防护”掩饰全权无障碍并每 5 秒振动通知强拉设置页。
- [[[sample] Copybara_MyBNL3sNag_bf56b2f4]] — 2025 年意大利银行定向 **Copybara** 样本（`My BNL`），复用完全相同的 `_create_ui2` 动态名称/图标替换引擎，将意大利语无障碍描述伪造成银行安全防护，并在拒权后每 3 秒并发弹通知与 Toast 持续施压。
