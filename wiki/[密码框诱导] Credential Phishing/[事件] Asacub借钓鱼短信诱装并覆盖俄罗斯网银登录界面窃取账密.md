---
title: "[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58A"
region: "俄罗斯/东欧"
date: "2018-08"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密

## 0. §四.4 界面诱骗一句话自检

> 受害者在短信诱导下载的伪装应用安装流程中授予短信与悬浮窗权限，并在打开俄罗斯网银时被高仿覆盖层登录框诱导输入网银账号密码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：俄罗斯/东欧 ｜ **时间**：`2018-08`
- **核心摘要**：Asacub木马在俄罗斯及周边大规模传播，通过诱骗查看照片的钓鱼短信诱导侧载安装，随后利用应用覆盖层界面窃取主流银行网银凭据，并拦截短信验证码完成账户盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 群发含图片查看诱饵的钓鱼短信诱使用户下载APK → 2. 诱导安装并申请短信与窗口覆盖等关键权限 → 3. 在受害者使用移动网银时弹出伪造登录界面骗取账密 → 4. 后台静默拦截银行短信验证码并回传攻击者服务器

## 3. 一手通报与诱骗话术原话

> This malware is distributed by means of phishing SMS messages that prompt the user to download photos.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击陌生短信中的文件下载链接，端侧安全策略应严格限制非默认短信与非金融应用申请悬浮覆盖及短信读取权限。

## 5. 一手核验信源

1. [The rise of mobile banker Asacub - Kaspersky Securelist](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)
2. [Trojan-Banker.AndroidOS.Asacub - Kaspersky Threats](https://threats.kaspersky.com/en/threat/Trojan-Banker.AndroidOS.Asacub/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Cerberus_TurkishAndroidGuncelleme_OverlayPin_a78eb5e0|[sample] Android_Cerberus_TurkishAndroidGuncelleme_OverlayPin_a78eb5e0（Cerberus土耳其语系统更新实样Android Güncelleme：28权限+悬浮窗+黑屏+锁屏窃PIN+WebView银行注入）]]（`sha256:a78eb5e01531` · 本地实样已落盘）
- [[samples/[sample] Android_Asacub_FakeDeleteToasts_78sLoop_4FieldHomoglyph_eabc604f|[sample] Android_Asacub_FakeDeleteToasts_78sLoop_4FieldHomoglyph_eabc604f（Asacub银行木马СМС - Послaние：仅12权限+3连假已删除Toast隐标伪装自毁+78秒延迟后台10秒无限死循环弹窗+全4字段西里尔拉丁同形字混排）]]（`sha256:eabc604fe6b5` · 本地实样已落盘）
- [[samples/[sample] Android_Svpeng_AESRussianToastPlayGoogle_3427862a|[sample] Android_Svpeng_AESRussianToastPlayGoogle_3427862a（俄罗斯银行木马Svpeng假Avito：AES加密俄语完全安全Toast+倒序伪装Play Google无障碍循环）]]（`sha256:3427862a88b3` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Asacub_10sLockBypassHomoglyph_87ffec0f|[sample] Android_Asacub_10sLockBypassHomoglyph_87ffec0f（俄罗斯银行木马Asacub 12权限样本：CМС-Пoслание混排同形字+每10.47秒越锁屏强弹故障窗）]]（`sha256:87ffec0fe0e7` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Asacub_CyrillicHomoglyphLockBypass_158c7688|[sample] Android_Asacub_CyrillicHomoglyphLockBypass_158c7688（俄罗斯银行木马Asacub 11权限样本：西里尔/拉丁同形字混排伪造系统应用+10秒越锁屏透明弹窗）]]（`sha256:158c76888778` · 本地APK与审计目录已落盘）
- [Asacub (`com.amputate.volunteer` / `c0cfd462`) — 三处拉丁-西里尔同形字+10.5秒循环假系统故障诱开无障碍自点击实测逆向](samples/[sample]%20Asacub_com.amputate.volunteer_c0cfd462.md)
