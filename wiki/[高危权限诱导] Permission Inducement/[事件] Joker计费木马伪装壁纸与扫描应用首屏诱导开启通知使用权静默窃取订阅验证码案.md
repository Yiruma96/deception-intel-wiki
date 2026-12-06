---
title: "[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-03"
hop: "Hop-81B"
ui_self_check: "受害者在系统通知使用权设置界面中，被壁纸与文档扫描应用首屏弹出的启用完整消息提醒功能话术诱导，手动开启了NotificationListenerService通知监听开关。"
---

# [事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在系统通知使用权设置界面中，被壁纸与文档扫描应用首屏弹出的启用完整消息提醒功能话术诱导，手动开启了NotificationListenerService通知监听开关。

## 1. 事件摘要与核心载体
趋势科技与微软安全团队披露Joker变种伪装壁纸与扫描工具上架应用商店，首屏诱导用户授予通知使用权，静默读取运营商增值订阅验证码并自动清除扣费短信通知。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将暗藏Joker动态加载模块的精美壁纸与趣味键盘应用上架官方商店诱骗用户下载 → 2. 应用首次启动即弹出引导提示要求跳转系统设置开启NotificationListenerService通知使用权 → 3. 获权后木马在后台隐蔽访问运营商WAP增值计费页面自动发起高额包月服务订阅请求 → 4. 木马实时监听状态栏提取验证短信中的一次性确认码填入网页并调用接口静默清除扣费通知

## 3. 权威披露原话与界面诱骗信号
> Joker reads this code by observing notification content via the NotificationListenerService component. The malware then enters the code into the input box on the page. Finally, it enables the subscription by clicking on the subscribe button.

## 4. 3B Agent 端侧防御与检测要点
审计非通讯类工具索取通知监听权限的合理性，实时拦截后台静默提取一次性验证码并批量清除短信通知的行为。

## 5. 权威一手信源
- [No Laughing Matter: Joker's Latest Ploy | Trend Micro](https://www.trendmicro.com/en_us/research/21/c/no-laughing-matter-joker-latest-ploy.html)
- [Toll fraud malware: How an Android application can drain your wallet - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/06/30/toll-fraud-malware-how-an-android-application-can-drain-your-wallet/)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Joker_PlayStore5StarClickBot_81d784ee|[sample] Android_Joker_PlayStore5StarClickBot_81d784ee（Joker/Reward Clean刷榜点击木马：藏身Solitaire纸牌游戏壳+获权自动在Google Play点5星提交与安装）]]（`sha256:81d784ee65a8` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Joker_AssistiveTouchIjiami_8194f75c|[sample] Android_Joker_AssistiveTouchIjiami_8194f75c（Joker爱加密壳仿iOS辅助触控Assistive Touch Control Centre：借悬浮球功能门槛与绝不收集数据承诺诱开无障碍）]]（`sha256:8194f75cb34b` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Joker_FakeCheckedSwitchIjiami_861a4f41|[sample] Android_Joker_FakeCheckedSwitchIjiami_861a4f41（Joker爱加密加壳桌面启动器：clickable=false假已开启Switch遮罩+残余iTouch隐私承诺+双HOME声明）]]（`sha256:861a4f41d668` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Joker_StarLabelIgnoreWarning_162ee177|[sample] Android_Joker_StarLabelIgnoreWarning_162ee177（Joker流氓安全工具：星号装饰★★Antivirus Security★★+说明文直教忽略系统隐私警告+2.5秒重跳）]]（`sha256:162ee177dea9` · 本地APK与审计目录已落盘）

- [`[sample] Joker_com.softkv.profd.puzzle_2fa0f389.md`](./samples/%5Bsample%5D%20Joker_com.softkv.profd.puzzle_2fa0f389.md) — 2026-10 Android 16（`targetSdk=36`）实测样本（Cocos2d 游戏外壳 + 零短信权限 + 冒充 Unity SDK 命名空间 `com.unity3d.services.notification.GamingNotifyService` 隐藏 A4 通知使用权 + `InMemoryDexClassLoader` + 零亮度 WebView 静默订购）
