---
title: "[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器"
type: case-study
category: 高危权限诱导
tags: [高危权限诱导, Android, A1无障碍诱导, TOASTAMIGO, 悬浮窗遮罩压栈, GIF动图教程, 国产启动器定向监听, 拒权死循环, 假应用锁]
date_updated: 2026-12-06
---

# [事件] TOASTAMIGO 伪装应用锁借全屏半透明遮罩与 GIF 动图覆盖设置页诱导无障碍劫持国产启动器

> **核心威胁画像**：**TOASTAMIGO**（趋势科技 Trend Micro 深度披露的 Toast Overlay / 无障碍单链武器化家族）以「智能应用锁（`Smart AppLocker`）」等实用工具为合法外衣进入应用商店或第三方分发渠道。样本刻意避免冷启动 0 秒强跳，而是在 `onResume` 延迟 **800ms** 后弹出在 Android 5.0+ 上不可取消（`setCancelable(Build.VERSION.SDK_INT < 20)`）的 `Attention` 弹窗，以「设备版本高于 Android 4.0.3，需开启无障碍才能轻松锁应用」为借口；用户点击确认进入系统无障碍列表的瞬间，样本立即调用 `WindowManager.addView` 压栈一层 **`TYPE_SYSTEM_ALERT` 全屏半透明黑色遮罩（`#aa000000`）并循环播放无文本 GIF 动画教学（`pic_accessibility_guide`）** 指导点选开关；更值得国产终端警惕的是，其无障碍配置 `packageNames` 明确锁定了 **小米（`com.miui.home`）、vivo（`com.bbk.launcher2`）、OPPO（`com.oppo.launcher`）、三星启动器以及 Google Play / 系统安装器**，在获权后兼具全窗口内容读取与按键过滤拦截（`canRequestFilterKeyEvents`）能力，用于静默安装推广与劫持点击。

---

## 一、核心 UI 诱导链与国产 OEM 定向特征

1. **延时软着陆 + 不可取消版本借口**：先展示看似正常的「应用锁」应用列表，延迟 800ms 后由后台检测无障碍未开启即弹出 `Attention` 对话框，用看似专业实则毫无因果关系的系统版本号借口（`This device version is above Android 4.0.3`）要求开启无障碍，并在 Android 5.0+ 锁死返回键与外部点击。
2. **跳后立即压栈半透明全屏遮罩 + 纯图片 GIF 教学**：在 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 执行后立刻在系统设置页上方叠加全屏半透明遮罩 `hint_set_accessibility.xml`，内嵌循环播放的 `GifImageView`（纯图像无可读文本，规避纯文本规则扫描），底部仅置单一 `Get It` 按钮，强迫用户按图索骥拨开无障碍开关。
3. **定向锁定国产主流 OEM 桌面与系统安装器**：在无障碍 XML 中精准指定监听 `com.miui.home`、`com.bbk.launcher2`、`com.oppo.launcher`、`com.sec.android.app.launcher`、`com.android.vending`、`com.android.packageinstaller`、`com.google.android.packageinstaller`、`com.android.settings`，以看似「收敛的包名列表」麻痹审查，实则精准覆盖应用安装、权限确认、卸载与桌面劫持全部咽喉页面。
4. **常驻伪装通知 + 拒权返回循环重弹**：全程挂起 `AppLocker / 服务运行中` 常驻通知制造已启用错觉；一旦用户在系统风险框点击 `Deny` 返回，800ms 后立刻再度弹出同一 `Attention` 诱导框（`RELAUNCHED_LURE_DIALOG`）。

---

## 二、检测与拦截要点（SG / HSDR / page-tagger / 3B Agent）

- **SG 静态图谱**：对工具/应用锁/省电类 App 声明 `AccessibilityService` 且同时满足 `canRequestFilterKeyEvents=true`、`packageNames` 覆盖 `packageinstaller` / `vending` / `settings` 及多家 OEM 桌面、`WindowManager` 叠加 `GifImageView` 全屏遮罩的组合直接标定高危。
- **HSDR 高敏行为识别**：紧盯「`startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 后 `≤ 1s` 内同一宿主进程立刻向 `WindowManager` 注入全屏半透明 `TYPE_SYSTEM_ALERT / TYPE_APPLICATION_OVERLAY` 视图（`COERCE_OVERLAY_STACK_ON_SETTINGS`）」的压栈诱导动作。
- **page-tagger / 3B Agent**：对内嵌 GIF/图片动图遮罩教学启用 OCR/视觉通道识别，并揭穿「`This device version is above Android 4.0.3`」这类过时系统版本强迫话术。

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_ToastAmigo_SmartAppLocker_JSONRomGifAutoAntiUninstall_2366a679|[sample] Android_ToastAmigo_SmartAppLocker_JSONRomGifAutoAntiUninstall_2366a679（TOASTAMIGO进阶实样Smart AppLocker：明文JSON任务表按ROM分流+全屏GIF录屏教学遮罩+无障碍自动点确定与拦截卸载警告）]]（`sha256:2366a679bfb6` · 本地实样已落盘）
- [[samples/[sample] Android_ToastAmigo_MigoAppLocker_11Perms_BlackToastOverlay_ec5c0f12|[sample] Android_ToastAmigo_MigoAppLocker_11Perms_BlackToastOverlay_ec5c0f12（TOASTAMIGO应用锁Migo AppLocker：仅11项权限+#aa000000全屏半透明Toast遮罩压设置页+取消即退出与onResume拒权死循环）]]（`sha256:ec5c0f128841` · 本地实样已落盘）

- [`[sample] TOASTAMIGO_com.agomi.applocker_79b0f540.md`](./samples/%5Bsample%5D%20TOASTAMIGO_com.agomi.applocker_79b0f540.md) — **全明文源码 + 真机动态 UTG 双证样本**（`com.agomi.applocker` / `Smart AppLocker`，实证 800ms 延迟不可取消弹窗、跳后压栈 `#aa000000` 全屏 GIF 动图遮罩、定向监听小米/OPPO/vivo/三星桌面与安装器及 `RELAUNCHED_LURE_DIALOG` 拒权循环）
- [[[sample] TOASTAMIGO_AppLockerGIFOverlay_5236d23c]] — 真机 UTG 实测 TOASTAMIGO 样本（外壳 `Smart AppLocker`，内部实为 `com.luna.powersaver` 自动安装/广告框架），冷启动以不可取消原生弹窗阻断，跳转系统无障碍列表瞬间叠加 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 动画遮罩指引点击，拒权 800ms 即重弹、点取消直接闪退逼迫妥协。
- [[[sample] TOASTAMIGO_KeyEventFilterGIF_97272fff]] — 真机 UTG 实测 TOASTAMIGO 变体（`com.goami.applocker`，`Smart AppLocker`），口头仅称“方便 Android 4.0.3+ 锁应用”，实际配置全事件监听、`canRetrieveWindowContent=true`、`canRequestFilterKeyEvents=true` 与全局手势，并以 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 压栈无障碍设置页逼权。
