---
title: "[事件] Android Doze与App Standby与ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS持久化保活诱导（2026-10更新）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-148A"
ui_self_check: "2026年10月22日更新的Android低电耗与应用待机模式规范详述Doze挂起后台网络与唤醒锁的硬限制，以及ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS直达免优化白名单弹窗，揭示几乎所有Android远控/银行木马安装后必诱“忽略电池优化”的底层动因。"
---

# [事件] Android Doze与App Standby与ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS持久化保活诱导（2026-10更新）

## 0. §四.4 界面诱骗一句话自检
> 2026年10月22日更新的Android低电耗与应用待机模式规范详述Doze挂起后台网络与唤醒锁的硬限制，以及ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS直达免优化白名单弹窗，揭示几乎所有Android远控/银行木马安装后必诱“忽略电池优化”的底层动因。

## 1. 事件摘要与核心载体
Android Developers官方《Optimize for Doze and App Standby》（2026年10月22日更新）明确系统在设备熄屏静置进入Doze或应用长期未交互进入App Standby后，会强制挂起网络访问、忽略WakeLock并推迟AlarmManager与JobScheduler任务，以防后台恶意驻留与耗电；同时系统开放ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS Intent供少数合规场景直接弹出“停止优化电池用量”系统对话框（无需跳转设置菜单）。该一键白名单弹窗已被银行木马、间谍软件与住宅代理SDK全面武器化：几乎所有Android远控木马在落地后均以“防止安全服务被系统误杀/保持实时推送”为借口诱骗用户点击“允许”，以维持24小时熄屏C2心跳与黑屏控屏能力。

## 2. 端侧交互行为链（4 阶段）
1. Android银行木马、远控RAT或隐蔽住宅代理SDK在熄屏后会遭Doze模式断网休眠，导致C2失联与后台任务中断 → 2. 恶意应用声明REQUEST_IGNORE_BATTERY_OPTIMIZATIONS并在首次引导中直接触发ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS系统弹窗，配合“避免后台断线/保障安全防护常驻”话术诱骗点击“允许” → 3. 进入免电池优化白名单后，恶意服务在设备熄屏深睡期仍可保持长连接心跳、执行夜间黑屏自动转账（ATS）或充当住宅代理出口节点 → 4. 端侧防线需将“非即时通讯/非闹钟类侧载应用索要忽略电池优化叠加无障碍/录屏权限”列为高危持久化驻留信号

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月Doze规范虽在熄屏期强断后台网络，但ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS一键白名单弹窗已成为远控与银行木马标配保活诱导环节。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与HSDR应对侧载应用在启动初期连续诱导“忽略电池优化 + 无障碍/通知监听/悬浮窗”的组合序列发出高危持久化告警。

## 5. 权威一手信源
- [Optimize for Doze and App Standby | App quality - Android Developers](https://developer.android.com/training/monitoring-device-state/doze-standby)
