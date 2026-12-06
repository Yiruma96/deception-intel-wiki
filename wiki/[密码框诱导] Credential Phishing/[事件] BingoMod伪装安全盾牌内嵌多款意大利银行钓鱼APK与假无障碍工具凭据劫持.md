---
title: "[事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持"
category: 密码框诱导
tags: [密码框诱导, BingoMod, Android银行木马, 意大利银行钓鱼, isAccessibilityTool伪造]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持

## 1. 事件与攻击范式概述
2025 年活跃于欧洲（尤其是意大利）的 BingoMod 银行木马变体常伪装为安全防护盾牌工具（如 `Scudo App`），包内直接内嵌仿冒目标银行的二阶段钓鱼 APK（`bnl.apk`、`hibank.apk`），冷启动以本地意大利语全屏 WebView 无跳过引导开启无障碍，并伪造 `isAccessibilityTool="true"` 规避系统受限设置警告，进而劫持网银登录与转账验证。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202505_BRATA_iSecurity_5Perm_ZeroA11y_6DEX_TapApk_f690e30b|Android 2025-05 BRATA 仿安全工具 iSecurity（仅 5 权限零无障碍却含防截屏探测/黑屏归零 + 拉取 tap.apk 实样）]]（`f690e30b6ee2` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_BRATA_TokenBNL_5Perm_ZeroA11y_FlagSecure_TapAPK_6327b82a|Android BRATA 仿意大利银行 token bnl（仅 5 权限零无障碍却含 6 项 DEX 原语 + 二阶段 tap.apk 实样）]]（`6327b82aaab7`，`Android`，永久落盘验证）
- [[[sample] BingoMod_ScudoEmbeddedAPKs_a769c40c]] — 2025 年真机 UTG 实测 BingoMod 意大利银行木马（`Scudo App`），内嵌 `bnl.apk`/`hibank.apk` 两款仿冒银行钓鱼载荷，冷启动无跳过全屏本地 WebView 借 `JavascriptInterface` 强跳无障碍设置，并伪造 `isAccessibilityTool="true"` 且省略服务说明掩盖真实能力。
