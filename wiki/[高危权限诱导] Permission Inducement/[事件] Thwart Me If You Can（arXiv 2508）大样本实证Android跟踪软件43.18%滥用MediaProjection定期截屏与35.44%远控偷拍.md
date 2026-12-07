---
title: "[事件] Thwart Me If You Can（arXiv 2508）大样本实证Android跟踪软件43.18%滥用MediaProjection定期截屏与35.44%远控偷拍"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-08"
hop: "Hop-120A"
ui_self_check: "面向Android 9及以上高版本系统加固环境下，大样本跟踪软件仍高频通过前置诱导或隐蔽配置获取MediaProjection屏幕捕获、相机与麦克风权限，在机主无感知下周期性截屏并响应远端指令静默偷拍与录音。"
---

# [事件] Thwart Me If You Can（arXiv 2508）大样本实证Android跟踪软件43.18%滥用MediaProjection定期截屏与35.44%远控偷拍

## 0. §四.4 界面诱骗一句话自检
> 面向Android 9及以上高版本系统加固环境下，大样本跟踪软件仍高频通过前置诱导或隐蔽配置获取MediaProjection屏幕捕获、相机与麦克风权限，在机主无感知下周期性截屏并响应远端指令静默偷拍与录音。

## 1. 事件摘要与核心载体
学术论文《Thwart Me If You Can: An Empirical Analysis of Android Platform Armoring Against Stalkerware》（arXiv:2508.02454，2025年8月）基于覆盖Android 9及以上版本的大规模跟踪软件（Stalkerware）语料库，按样本targetSDKVersion匹配真实仿真环境开展实证测量：结果显示语料库中有高达43.18%（3,636枚）样本定期滥用MediaProjection API静默截取受害者屏幕画面，35.44%（2,985枚）样本在接收远端指令或特定事件触发时静默调用摄像头偷拍照片，同时大量样本在用户非活跃期间持续录制环境音频，揭示即便在高版本平台加固下，诱导授权录屏与音视频监控依然泛滥。

## 2. 端侧交互行为链（4 阶段）
1. 施害方通过物理接触或社工伪装在目标Android 9+设备安装跟踪软件并按指引授予录屏、相机与录音权限 → 2. 样本针对目标targetSDKVersion规避平台后台限制并隐蔽常驻后台服务 → 3. 逾四成样本周期性调用MediaProjection API持续截取受害者屏幕敏感聊天与金融画面 → 4. 逾三成样本在收到远端指令时静默驱动摄像头偷拍并后台录制环境音频外传

## 3. 权威披露核心信号与界面诱骗机制
> 大规模Android跟踪软件实证表明，43.18%（3,636枚）样本定期滥用MediaProjection截屏，35.44%（2,985枚）样本支持远端指令静默偷拍，突显录屏与传感器权限持续滥用风险。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR中强化MediaProjection持久会话周期性显著提醒与熄屏/后台态相机麦克风强制拦截，并结合SG静态识别兼备录屏、隐藏图标与远控偷拍指令的跟踪软件特征。

## 5. 权威一手信源
- [Thwart Me If You Can: An Empirical Analysis of Android Platform Armoring Against Stalkerware - arXiv:2508.02454](https://arxiv.org/html/2508.02454)
