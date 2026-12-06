---
title: "[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "印尼"
date: "2025-10"
ui_self_check: "受害者在假 \"Personal Information Verification\" 覆盖层，被身份核验话术诱导开启无障碍并输入银行凭据。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 "Personal Information Verification" 覆盖层，被身份核验话术诱导开启无障碍并输入银行凭据。

## 1. 事件摘要与核心载体
Cyfirma 2025 年 10 月披露 BankBot-YNRK 仿冒印尼数字身份政务应用，诱骗开启无障碍与设备管理员后，在关键环节弹出高仿 "Personal Information Verification" 覆盖层窃取银行凭据。

## 2. 端侧交互行为链（4 阶段）
1. 诱导安装仿冒数字身份政务 APK → 2. 索取无障碍与设备管理权限 → 3. 弹出高仿个人信息核验覆盖层 → 4. 窃取提交的银行卡密并远程操控。

## 3. 权威披露原话与界面诱骗信号
> Personal Information Verification

## 4. 3B Agent 端侧防御与检测要点
政务身份核验应用绝不会索取无障碍服务控制屏幕，端侧对非官方政务包名叠加覆盖层进行阻断。

## 5. 权威一手信源
- [Cyfirma: Investigation Report on Android/BankBot-YNRK](https://www.cyfirma.com/research/investigation-report-android-bankbot-ynrk-mobile-banking-trojan/)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202111_Sova_NHS_COVID19_ZeroBrightness_A11yCoaching_1981394e|Android 2021-11 Sova 仿英国 NHS COVID-19 公共卫生应用（无障碍图文引导 + 屏幕黑屏归零 + VPN 原语实样）]]（`1981394e719b` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202306_Cerberus_TurkishEBA_TripleCrown_AOSP_DynamicDEX_7a65b831|Android 2023-06 Cerberus 仿土耳其教育部网课应用 EBA（三冠组件 a11y+admin+notif + AOSP 测试钥 + 动态 DEX 实样）]]（`7a65b831c9f7` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202611_AndroRAT_GoogleServiceFramework_SDK22_6DEX_ScreenSpy_b3ae61c0|Android 2026-11 AndroRAT 伪装 Google Service Framework（SDK 22 降级 + 录屏/虚拟屏/锁屏 PIN 6 项 DEX 原语实样）]]（`b3ae61c01e9a` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_202612_UzbekWeddingJpeg_Homoglyph_EncryptedARSC_ForgedBT_9d0e8b4d|Android 2026-12 乌兹别克婚礼照假扩展名 APK Tօ ’ ʏdan arxivi(10).jpeg（亚美尼亚同形字 + 加密 ARSC 隐藏 Play Protect 冒充实样）]]（`9d0e8b4d5c78`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Ajina_MeningRasmlarim_Homoglyph_ZeroA11y_202612_816b10d7|Android 2026-12 Ajina 乌兹别克相册诱饵 mеning rаsmlаrim（西里尔同形字 + 13 权限零无障碍实样）]]（`816b10d7a92f`，`Android`，永久落盘验证）

- [`[sample] BankBot_com.tumuluses.gastrocnemius_d921e4c5.md`](./samples/%5Bsample%5D%20BankBot_com.tumuluses.gastrocnemius_d921e4c5.md) — 2026 强加壳 + 真机破壳 UTG 双证（9.6 MB XOR `0x4F` 损坏头 DEX + 700+ 阿拉伯变音符同形方法 + 仅 2 项权限 + 真机捕获单按钮 `ALLOW`、伪 `Play Store` 空通知背书与 `RELAUNCHED_LURE_DIALOG`）
- [BankBot 2026 (`com.quadrigeminate.hydrocatalysis` / `a0610f08`) — 逐字符插入U+200B零宽空格名Müzik+极简2权限与GIF禁返回引导实测逆向](samples/[sample]%20BankBot_Muzik_U200B_a0610f08.md)
- [BankBot 2026 (`com.starryheaded.defrauds` / `decf0f2e`) — 零宽空格Müzik+先强制通知权后三星私有无障碍深链高亮实测逆向](samples/[sample]%20BankBot_Muzik_SamsungDeepLink_decf0f2e.md)
- [[[sample] BankBot_SistemGuncelleme_038000aa]] — 2024 年真机 UTG 实测土耳其语 BankBot 样本，应用名与无障碍服务名双双冒充 `Sistem Güncelleştirmesi`（系统更新）且零 `description`，核心引导与设置页压栈遮罩全封存于加密 repack 二阶段，静态同样残留黑产 `com.example.root.myapplication` 模板痕迹。
- [[[sample] BankBot_PostegroNativeCrypt_a8c0df95]] — 真机 UTG 实测土耳其区 BankBot 样本（`com.themdont25`，`Postegro`），空壳 DEX 在启动时经 Native 层解密高熵资源还原全套诱导链，无障碍描述 `hssaAnk` 仅赤裸写一句土耳其语“启用无障碍服务”而无任何功能说明。
- [[[sample] BankBot_FlashPlayerSelfHide_e9e35896]] — 真机 UTG 实测 BankBot 样本（`Flash Player`），冷启动立即隐藏桌面图标并以 700ms–1s 循环反复强拉无障碍页叠加居中 Toast 提示，大量辅助 Activity 标签置空隐藏任务名，同步串行收割设备管理器与电池白名单。
- [[[sample] BankBot_WAUpdate15sHide45sSuicide_48618153]] — 2025 年 Pool-02 实测葡语 BankBot 样本（`com.gelini` / 内部 `com.irifix`，`'Atualização WA [4ed5]'`），冷启动以更新 WhatsApp 为名逼开无标签 `AccService`，同时设置 **15 秒自动隐藏桌面图标、45 秒未获权自动退出自杀**对抗动态分析，获权后弹窗宣称“更新成功”完成心理闭环。
