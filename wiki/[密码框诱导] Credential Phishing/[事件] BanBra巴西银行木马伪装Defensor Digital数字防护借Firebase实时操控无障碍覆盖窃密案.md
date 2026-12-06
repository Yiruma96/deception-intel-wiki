---
title: "[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
tags: ["密码框诱导", "高危权限诱导", "BanBra", "Firebase远控", "无障碍服务", "全屏悬浮WebView", "巴西银行木马", "在野样本"]
family: "BanBra"
platform: "Android"
---

# [事件] BanBra 巴西银行木马伪装 Defensor Digital 数字防护借 Firebase 实时操控无障碍覆盖窃密案

## 1. 事件与威胁概要
**BanBra** 是活跃于拉丁美洲（以巴西金融机构与网银用户为核心目标）的银行凭据窃取木马家族，ESET WeLiveSecurity 于 2020 年披露了该家族极具隐蔽性的极简架构演进：放弃传统庞杂的短信/通话权限声明，仅保留 `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 与全能力无障碍服务（`canRetrieveWindowContent=True` + `canPerformGestures=True`），转而以 Google **Firebase Realtime Database**（如 `remotebrazil[.]firebaseio[.]com`）作为高隐蔽云端指令通道，由攻击者实时读取银行应用控件树并注入点击、文本输入与锁屏遮罩完成资金转移与密码窃取。

## 2. 界面诱骗与多权限串联链路
1. **极简“零信息量”胁迫弹窗**：以“Defensor Digital（数字防护者）”安全人设外壳冷启动，先强推 `ACTION_MANAGE_OVERLAY_PERMISSION`（拒权则在 `onActivityResult` 中无限重跳）与 `ACTION_MANAGE_WRITE_SETTINGS`（修改系统设置），随即弹出 `setCancelable(false)`、单按钮 `OK` 的原生弹窗（标题 `Warning`、正文仅 `Permission is needed`，与系统无障碍 `android:description` 完全一致），刻意隐藏真实远控意图。
2. **开源 FakeLock 模板复用 + 全屏触摸截获叠层**：`TopService` 可按 Firebase 远控指令拉起 `type=2006/2038` 全屏悬浮 `WebView` 加载本地 `assets/help.html`（复用开源项目 `FakeLock | Help`，整屏展示 `sample.gif` 图像并注册 `OnTouchListener` 吞噬触摸），在银行交易与密码录入阶段实现黑屏/假界面遮盖。

## 3. 公开参考来源
- ESET WeLiveSecurity (2020-05-22): *Insidious Android malware gives up all malicious features but one to gain stealth* (`hxxps://www[.]welivesecurity[.]com/2020/05/22/insidious-android-malware-gives-up-all-malicious-features-but-one-gain-stealth/`)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Ghimob_8PermGoogleDefender_2add8850|[sample] Android_Ghimob_8PermGoogleDefender_2add8850（巴西银行木马Ghimob 8权限假Ative o Google Defender：显式组件优先回退隐式跳转+密文资源池）]]（`sha256:2add88505e90` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Brata_4PermAppSealingGreatVault_f9dc40a7|[sample] Android_Brata_4PermAppSealingGreatVault_f9dc40a7（BRATA 4权限商业加密壳GreatVault：AppSealing全包加密+中性协助服务无描述全权无障碍）]]（`sha256:f9dc40a7dd2a` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Brata_4PermRemoteExpiredUpdate_4cdbd105|[sample] Android_Brata_4PermRemoteExpiredUpdate_4cdbd105（BRATA 4权限远端下发弹窗样本Out Protect：假应用已过期诱导更新实跳无障碍+int数组位运算藏串）]]（`sha256:4cdbd105ab81` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Ghimob_8PermGoogleDocsDefender_004542ce|[sample] Android_Ghimob_8PermGoogleDocsDefender_004542ce（巴西银行木马Ghimob 8权限假Habilitar GoogleDocs：伪造settingsActivity指向GoogleDefender+30分钟通知拉回）]]（`sha256:004542ceec2e` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Brata_4PermRecordLowOverlay_d9bc87ab|[sample] Android_Brata_4PermRecordLowOverlay_d9bc87ab（BRATA全库最低4权限无障碍银行木马Privacy Titan：5秒自消浮层+35秒循环+伪Google签名）]]（`sha256:d9bc87ab45b0` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_BrazilAmbev_SystemKeyboardRAT_9263a05f|[sample] Android_BrazilAmbev_SystemKeyboardRAT_9263a05f（巴西企业马甲ambev同源银行木马：System Keyboard伪装+设备绑定手机号不匹配诱导+手势盗刷）]]（`sha256:9263a05f6ca2` · 本地实样已落盘）
- [[samples/[sample] Android_BrazilNubank_SystemKeyboardRAT_cb08024c|[sample] Android_BrazilNubank_SystemKeyboardRAT_cb08024c（巴西数字银行SEGURANÇA NUBANK安全包木马：内部app_name伪装System Keyboard+手势点击+设备锁）]]（`sha256:cb08024c0c1f` · 本地实样已落盘）
- [[samples/[sample] Android_Brata_6PermWhatsAppUpdateLoop_53959369|[sample] Android_Brata_6PermWhatsAppUpdateLoop_53959369（BRATA极简6权限假WhatsApp 2.5更新：伪Google Inc.签名+每秒轮询+45秒自重启死循环）]]（`sha256:5395936963df` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Ghimob_10PermAdobeCipherARSC_b015c99a|[sample] Android_Ghimob_10PermAdobeCipherARSC_b015c99a（巴西银行木马Ghimob 10权限假Adobe reader：resources.arsc全串自定义编码+onActivityResult 333→20死循环）]]（`sha256:b015c99ad510` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Brata_VivoFreeNet8Perm_dcdcacaf|[sample] Android_Brata_VivoFreeNet8Perm_dcdcacaf（巴西银行远控BRATA 8权限极简样本：假Vivo免费上网+5秒延迟单按钮逼权+假卸载提示藏图标）]]（`sha256:dcdcacafacb1` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Ghimob_FontResourceCipher_80c29c90|[sample] Android_Ghimob_FontResourceCipher_80c29c90（巴西银行木马Ghimob 7权限极简包：字符串伪装abc_font_family字体资源加密并直跳无障碍服务页）]]（`sha256:80c29c908818` · 本地APK与审计目录已落盘）
- [BanBra (`com.brazil.android.free` / `b5a64791`) — Defensor Digital极简弹窗+Firebase实时远控与FakeLock全屏GIF叠层实测逆向](samples/[sample]%20BanBra_com.brazil.android.free_b5a64791.md)
- [[[sample] BanBra_DefensorIDFirebase_bbfb6ded]] — 巴西 **BanBra** 银行木马实测样本（`com.secure.protect.world`，`DEFENSOR ID`），空壳主界面弹单按钮不可取消弹窗直跳无障碍、拒授悬浮窗即递归重跳，获权后注册为 Firebase 远控节点下发全屏 WebView GIF 假锁屏实施后台网银盗刷。
