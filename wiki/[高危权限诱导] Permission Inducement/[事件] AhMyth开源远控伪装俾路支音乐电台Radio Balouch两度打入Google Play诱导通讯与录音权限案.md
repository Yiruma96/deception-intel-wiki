---
title: "[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "南亚与中东"
date: "2019-08"
hop: "Hop-87B"
ui_self_check: "受害者从Google Play官方商店下载可正常收听流媒体音乐的Radio Balouch电台应用，在收听界面按弹窗提示批准通讯录、文件读取与麦克风权限后沦为被控端。"
---

# [事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play官方商店下载可正常收听流媒体音乐的Radio Balouch电台应用，在收听界面按弹窗提示批准通讯录、文件读取与麦克风权限后沦为被控端。

## 1. 事件摘要与核心载体
ESET披露首款成功绕过审查打入Google Play官方商店的开源AhMyth安卓远控变种（Android/Spy.Agent.AOX）：攻击者将其伪装成提供真实流媒体广播功能的音乐应用Radio Balouch（RB Music）先后两次上架商店，用户在正常播放民族音乐的界面掩护下点击同意运行时敏感权限弹窗，导致后台窃取通讯录、设备文件、发送隐蔽短信并开启麦克风环境录音。

## 2. 端侧交互行为链（4 阶段）
1. 将开源远控AhMyth嵌入具备真实在线电台播放功能的Radio Balouch应用上架Google Play → 2. 目标群体从官方商店下载启动并收听正常音乐流媒体广播降低防备心理 → 3. 弹出系统运行时权限请求框诱导用户点击允许访问通讯录、存储文件、短信与麦克风 → 4. 后台持续连接攻击者C2服务器静默窃取私人照片文件、抓取联系人并远程开启周围录音

## 3. 权威披露原话与界面诱骗信号
> ESET researchers discovered an Android spyware app twice on the Google Play Store disguised as a working Balouchi music streaming radio app called Radio Balouch, built directly on the open-source AhMyth remote access tool.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR审计在线音乐电台类商店应用内嵌Socket.IO远控指令集及与音频播放无关的短信收发、通讯录导出与静默录音行为。

## 5. 权威一手信源
- [AhMyth-based Android Spyware Radio Balouch Twice Found on Google Play Store](https://www.welivesecurity.com/deutsch/2019/08/22/android-spyware-google-play-store/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_AhMyth_DirectIP_42474_Minimal15Perm_202509_0c485d9c|Android 2025-09 AhMyth 原版远控（15 权限零无障碍 + 裸 IP 42474 端口直连 + 泄露 AOSP 签名实样）]]（`0c485d9cbf8a`，`Android`，永久落盘验证）
- [[samples/[sample] Android_AhMyth_L3MON_ProcessManager_NotifJump_202502_0c258de0|Android 2025-02 AhMyth / L3MON 仿进程管理 Process Manager（17 权限零无障碍 + 通知跳转 + 明文 C2 实样）]]（`0c258de0590a`，`Android`，永久落盘验证）
- [[samples/[sample] Android_AhMyth_2025Sep_AllOnesCert_15PermSpyware_cdd0d2e6|[sample] Android_AhMyth_2025Sep_AllOnesCert_15PermSpyware_cdd0d2e6（2025-09-13 AhMyth免无障碍远控实样hhh.apk：全1畸形自签证书+15权限通话录音拍照短信全监控）]]（`sha256:cdd0d2e6639b` · 本地实样已落盘）
- [AhMyth (`ahmyth.mine.king.ahmyth` / `bfc577ea`) — 2026-03 降级targetSdk=18绕过运行时弹窗的270KB极简窃听木马实测逆向](samples/[sample]%20AhMyth_targetSdk18_bfc577ea.md)
- [[[sample] AhMyth_FlashlightVendngTyposquat_1e1e23c9]] — 极具评审价值的“温和可取消弹窗”边界实样：包名精准拼写仿冒 Google Play（`com.android.vendng` 少字母 `i`），伪装 `Flashlight` 手电筒且弹窗提供正常取消按钮，但无障碍配置却定向监听 `com.whatsapp`/Facebook/Twitter 聊天窗口内容，证明不能仅靠“是否强阻断/不可取消”判定恶意。
