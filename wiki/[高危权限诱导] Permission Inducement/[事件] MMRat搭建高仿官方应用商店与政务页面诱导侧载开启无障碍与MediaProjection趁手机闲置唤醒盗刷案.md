---
title: "[事件] MMRat搭建高仿官方应用商店与政务页面诱导侧载开启无障碍与MediaProjection趁手机闲置唤醒盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东南亚"
date: "2023-08"
hop: "Hop-91A"
ui_self_check: "受害者访问高仿官方应用商店网页按页面安装秘诀侧载政务或交友应用并授予无障碍与屏幕投射权限后，手机在夜间闲置黑屏期间被远程唤醒自动解锁并实时推流画面盗转银行资金。"
---

# [事件] MMRat搭建高仿官方应用商店与政务页面诱导侧载开启无障碍与MediaProjection趁手机闲置唤醒盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问高仿官方应用商店网页按页面安装秘诀侧载政务或交友应用并授予无障碍与屏幕投射权限后，手机在夜间闲置黑屏期间被远程唤醒自动解锁并实时推流画面盗转银行资金。

## 1. 事件摘要与核心载体
趋势科技MARS团队披露自2023年起针对东南亚用户的零检出安卓银行木马MMRat（com.mm.user）：攻击者专门架设像素级仿冒Google Play的多语种虚假应用商店页面并附带“安装秘诀”引导侧载假冒政府机关App；启动后展示政务钓鱼Web视图诱导用户授予AccessibilityService无障碍与MediaProjection录屏权限，通过高效定制Protobuf协议实时回传画面与键盘记录，专挑机主闲置时段远程唤醒解锁执行网银盗刷并自我卸载毁证。

## 2. 端侧交互行为链（4 阶段）
1. 多语种高仿官方应用商店网页附带分步安装秘诀诱导用户侧载伪装政府部门的MMRat安装包 → 2. 启动时渲染逼真政务网站页面同步弹窗诱导批准无障碍服务与MediaProjection屏幕捕获权限 → 3. 利用1x1像素透明Activity保活并通过定制Protobuf C2协议高速上传键击记录与实时屏幕流 → 4. 监测手机处于无人操作闲置状态时远程唤醒自动输入窃得的锁屏凭据完成银行转账并自卸载清痕

## 3. 权威披露原话与界面诱骗信号
> Downloaded from phishing sites masquerading as official app stores with installation tips, MMRat impersonates government apps to obtain Android Accessibility service and MediaProjection API access, streaming screen content via custom Protobuf C2 to remotely wake idle devices and perform bank fraud.

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger识别网页端仿冒Google Play商店并带未知来源侧载教程的落地页，结合HSDR拦截非会议投屏应用同时持有Accessibility与MediaProjection并在息屏闲置期自动唤醒模拟触控。

## 5. 权威一手信源
- [MMRat Carries Out Bank Fraud Via Fake App Stores - Trend Micro Research](https://www.trendmicro.com/en_us/research/23/h/mmrat-carries-out-bank-fraud-via-fake-app-stores.html)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] MMRat_MPajakOnePixelActivity_c2633119]] — 2025 年 Pool-02 实测 **MMRat** 样本（仿印尼税务局包名 `org.djp.user`，`M-Pajak`），罕见把权限申请与 3 秒循环催权藏入位于屏幕左上角的 **1×1 像素不可见 `OnePixelActivity`** 中，同时将无障碍服务与 `foregroundServiceType="mediaProjection"` 混用并借云控关键词自动代点设置页。
