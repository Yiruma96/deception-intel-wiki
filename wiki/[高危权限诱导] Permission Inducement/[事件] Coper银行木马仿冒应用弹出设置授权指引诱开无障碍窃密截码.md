---
title: "[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "土耳其/全球"
date: "2025-08"
ui_self_check: "受害者在仿冒银行/实用工具及权限引导界面，被授权指引话术诱开无障碍等高危权限，遭覆盖层窃密与截码。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒银行/实用工具及权限引导界面，被授权指引话术诱开无障碍等高危权限，遭覆盖层窃密与截码。

## 1. 事件摘要与核心载体
卡巴斯基 2025 上半年移动威胁报告披露银行木马同比增近 4 倍，其中 Coper 在土耳其等地通过仿冒应用与分步授权引导诱开无障碍权限窃取凭证与 OTP。

## 2. 端侧交互行为链（4 阶段）
1. 侧载仿冒银行或工具 APK → 2. 界面弹出分步设置授权指引 → 3. 无障碍服务自动提权自保 → 4. 弹出覆盖层窃密并拦截 OTP。

## 3. 权威披露原话与界面诱骗信号
> Coper is designed to steal sensitive financial and personal information

## 4. 3B Agent 端侧防御与检测要点
禁止按照非官方应用内嵌设置引导页开启无障碍权限，端侧监控自动点击授权按钮行为。

## 5. 权威一手信源
- [Kaspersky: Attacks on Smartphones Increased in H1 2025](https://www.kaspersky.com/about/press-releases/kaspersky-report-attacks-on-smartphones-increased-in-the-first-half-of-2025)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202501_Hook_ChromeUpdate_33Perm_TripleCrown_ZeroLauncher_c68ac554|Android 2025-01 Hook 银行木马 Chrome Update（33 权限三冠组件 + 零桌面图标 + 汤加 TO 随机词证书实样）]]（`c68ac554dc7b` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202509_Coper_Chrome_TripleCrown_NanjingNP_DynamicDEX_4256c320|Android 2025-09 Coper 仿 Chrome 银行木马（30 权限三冠组件 + 南京 CN=np 壳签 + 动态 DEX 加载实样）]]（`4256c320578b` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_Coper_Chrome_DebugSigned_ProtectDevice_A11y_6dda51e2|Android Coper 仿 Chrome（33 权限三高危组件 + Android Debug 签名 + 保护设备无障碍诱导实样）]]（`6dda51e294cc`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Coper_GoogleChrome_ZeroLauncher_DualSigned_202602_90ac6435|Android 2026-02 Coper 仿 Google Chrome（零桌面图标 + 39 权限三高危组件 + Debug/NP 双重签名实样）]]（`90ac64358498`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Coper_2026Feb_ChromeDualSignedNP_dbcf1e78|[sample] Android_Coper_2026Feb_ChromeDualSignedNP_dbcf1e78（2026-02-03 Coper仿Google Chrome银行木马：Android Debug+南京NP双签名+libuoIN.so原生加载+无障碍与设备管理）]]（`sha256:dbcf1e78a34e` · 本地实样已落盘）
- [[samples/[sample] Android_Coper_2025NativeRawDecrypt_2cb003e8|[sample] Android_Coper_2025NativeRawDecrypt_2cb003e8（2025 Coper原生SO解密raw加密DEX：假Google Chrome土语无障碍描述与全量随机组件名）]]（`sha256:2cb003e84f12` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Coper_2026QSTileZeroLauncher_6406d67b|[sample] Android_Coper_2026QSTileZeroLauncher_6406d67b（2026 Coper无桌面图标加壳样本：借快捷设置磁贴QS_TILE与IA_SETTINGS伪入口+res/raw/piiyq加密DEX）]]（`sha256:6406d67b9abe` · 本地APK与审计目录已落盘）
- [[[sample] Coper_GoogleChrome_faa77497]] — 2026-02-03 捕获的 Coper 银行木马（SDK 33，1.18 MB），以 `Android Debug` 证书签发并冒充 `Google Chrome`，申请 41 项高危权限并同时注册无障碍、设备管理器与通知监听组件，DEX 深度加壳致静态行为串归零。
- [[[sample] Coper_ChromeExcludeRecents_b8e8b584]] — 2025 年真机 UTG 实测 Coper 样本（`com.upon.front`），桌面与无障碍服务共用 `@7F030001` 冒充 `Chrome` 且刻意缺失 `android:description`，启动入口设 `excludeFromRecents=true` 隐藏最近任务痕迹，真实引导界面全由动态解密载荷运行期推送。
- [[[sample] Coper_ChromeServisileriTypo_fd1b4b38]] — 2025 年 Pool-02 实测 Coper 样本（`com.nameown12`，`Chrome`），冷启动经透明无界面入口调用 `setClassName` 直跳无障碍页并辅以 WebView JS 桥，其土耳其语无障碍描述拼写错误 `Servisileri` 与同池 Octo 样本一字不差，实证两大家族复用同一套土耳其语加壳构建器。
