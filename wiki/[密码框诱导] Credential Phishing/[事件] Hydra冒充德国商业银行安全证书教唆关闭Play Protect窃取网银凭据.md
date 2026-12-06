---
title: "[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据"
category: 密码框诱导
tags: [密码框诱导, Hydra, 德国商业银行, DexProtector, 关闭PlayProtect教唆]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据

## 1. 事件与攻击范式概述
欧洲活跃的 Hydra 银行木马借 DexProtector 加壳，伪装成德国商业银行安全证书更新组件（`Commerzbank Sicherheitszertifikat`），以四步图文教学同时教唆受害者关闭 Google Play Protect 并开启无描述的 `InjAccessibilityService`，随即劫持网银凭据与交易验证码。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] Hydra_CommerzbankCert_ceb48e4b]] — 2024 年真机 UTG 实测 Hydra 银行木马（`Commerzbank Sicherheitszertifikat`），DexProtector 加壳，以“安全更新+关闭 Google Play Protect/Scan device”恐吓四步教学配全屏悬浮指引诱开无名无描述的 `InjAccessibilityService`。
