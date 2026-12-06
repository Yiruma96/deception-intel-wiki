---
title: "[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密"
category: 密码框诱导
tags: [密码框诱导, GoldDigger, GoldFactory, 印尼税务钓鱼, CORETAX, M-Pajak, Unicode不可见字符]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密

## 1. 事件与攻击范式概述
华语背景的 GoldFactory/GoldDigger 银行木马集群在 2025–2026 年持续深耕东南亚政务与财税诱饵，批量仿冒印度尼西亚税务总局官方门户 `CORETAX` 与 `M-Pajak`，内置 `FocusService` 无障碍服务、`DeviceReceiver` 设备管理器及 `libgod.so`/Tencent Matrix 原生库，休眠桌面别名刻意使用不可见 Unicode 字符 `U+2064`（Invisible Plus）实现隐匿切换，并遗留简体中文输入校验规则明文。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_GoldDigger_2025VietnamETax_e5bf54c8|[sample] Android_GoldDigger_2025VietnamETax_e5bf54c8（2025 GoldDigger越南国家电子税务THUẾ ĐIỆN TỬ：DPT壳+Manifest节点属性污染+CN=Th证书）]]（`sha256:e5bf54c84500` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_GoldDigger_2025SKYAirlineDualEvasion_ba43c41c|[sample] Android_GoldDigger_2025SKYAirlineDualEvasion_ba43c41c（2025 GoldFactory智利航司SKY Airline：伪造isAccessibilityTool+Manifest属性污染+DPT壳三重对抗）]]（`sha256:ba43c41c76fa` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_GoldDigger_LATAMAirlinesCNLeak_ecc66932|[sample] Android_GoldDigger_LATAMAirlinesCNLeak_ecc66932（GoldFactory拉美航司马甲LATAM Airlines：同源CN=Th指纹与简体中文密码提示跨洲复用）]]（`sha256:ecc66932f774` · 本地实样已落盘）
- [[samples/[sample] Android_GoldDigger_ThaiPensionCNLeak_a936fa31|[sample] Android_GoldDigger_ThaiPensionCNLeak_a936fa31（GoldFactory泰国假政务Digital Pension：泰语无障碍说明内竟泄露简体中文密码规则提示与CN=Th指纹）]]（`sha256:a936fa310870` · 本地实样已落盘）
- [[samples/[sample] Android_GoldDigger_2025ManifestPollution_1f2cd026|[sample] Android_GoldDigger_2025ManifestPollution_1f2cd026（2025菲律宾政务马甲eGOVph GoldDigger：Manifest伪造属性名污染反解析+DPT壳+录屏摄麦窃密）]]（`sha256:1f2cd0269f8c` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_GoldDigger_MPajakTax_704b519e|[sample] Android_GoldDigger_MPajakTax_704b519e（GoldDigger/GoldFactory 18.4MB印尼税务M-Pajak木马：同源CN=Th随机MD5证书与49权限无障碍窃密）]]（`sha256:704b519e1ec9` · 本地实样已落盘）
- [[samples/[sample] Android_GoldDigger_DigitalPension_174ef805|[sample] Android_GoldDigger_DigitalPension_174ef805（GoldDigger/GoldFactory 16.6MB假政务养老金应用Digital Pension：49权限+无障碍+CN=Th同源构建指纹）]]（`sha256:174ef805f089` · 本地实样已落盘）
- [[[sample] GoldDigger_CoretaxU2064_cd265fdd]] — 18.1 MB GoldDigger 印尼税务木马（伪装官方新税制门户 `CORETAX`，47 权限），休眠桌面别名 `AliasTmpActivity` 刻意采用不可见 Unicode 字符 `U+2064`（Invisible Plus）实现无名隐藏，内嵌 `libgod.so` 与加密串 `[.WBh]`，并泄露简体中文密码提示 `'请输入6–12位，最少1个字母+数字组合'`。
- [[[sample] GoldDigger_MPajakU2064_edbf6a19]] — 18.4 MB 同源 GoldDigger 变体，冒充印尼税务移动门户 `M-Pajak`，无障碍服务类采用 3 段 33 位随机哈希路径（`c0514d02...service.FocusService`），完整复现 `U+2064` 不可见别名、`libgod.so`、加密尾标 `[.Iny]` 与简体中文密码提示串。
- [[[sample] GoldDigger_LATAMAirlines_97b9c423]] — 重磅跨洲溯源实证：华语背景 **GoldFactory/GoldDigger** 银行木马（`libASDFGHJ.so` + 49 权限 + 3 桌面别名 + 无障碍 + 设备管理器）不再局限于东南亚政务，已直接换皮冒充南美最大航司 **`LATAM Airlines`**，却在 `account_no_number` 仍未清理干净地残留简体中文提示 `'请输入6–12位，最少1个字母+数字组合'`。
- [[[sample] GoldDigger_IKD_OEMAutoClick_7bf9f87f]] — 2025 年 GoldDigger 印尼政务电子身份证样本（`Identitas Kependudukan Digital`，引导文案又称 `ssoconnect 安全系统`），通过 `ActivationActivity → CheckPermissionActivity → WaitCheckActivity` 三段链条步步紧逼开启 `FocusService`，并内置多厂商系统设置页控件 ID 实现自动点击确认。
- [[[sample] GoldDigger_IKD_LiveKitStream_9dcd3f15]] — 2025 年 **GoldDigger** 印尼政务身份样本（`Identitas Kependudukan Digital`），伪造 `isAccessibilityTool="true"` 规避 Android 13+ 受限警示，通过 `Splash→CheckPermission→TransplentPermission→Activation` 四步诱权后启用商业音视频框架 **LiveKit** 实时推流受害者屏幕、麦克风与摄像头。
- [[[sample] GoldDigger_ThaiPEASmartPro_518a2fd1]] — 2025 年泰国定向 **GoldDigger** 样本（冒充泰国地方电力局官方电费应用 `PEA SMART PRO`），同步启用伪造 `isAccessibilityTool="true"`、休眠隐形别名 `asd.fgh.component.AliasTmpActivity` 与泰文隐私保证话术诱导开启无障碍窃取泰国网银凭据。
