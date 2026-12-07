# [事件] Android 18（API 38，2026-12-03发布）禁止Intent隐式URI授权（EXTRA_STREAM/EXTRA_OUTPUT）：封堵跨应用分享与拍照意图文件泄露

- **追踪批次**：`Hop-154A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月3日发布的Android 18官方Release Notes正式规定不再自动为ACTION_SEND/ACTION_SEND_MULTIPLE的EXTRA_STREAM与ACTION_IMAGE_CAPTURE的EXTRA_OUTPUT添加隐式URI读写权限授予，封堵同机恶意应用借Intent劫持窃取敏感分享文件与拍照原图。

## 1. 机制与诱骗面综述

Android Developers于2026年12月3日发布的《Android 18 Release Notes（API level 38）》重点强化了跨应用Intent文件授权安全：自Android 18起，系统不再为发送方未显式声明ClipData与权限标志的ACTION_SEND、ACTION_SEND_MULTIPLE（含EXTRA_STREAM中的Content URI）以及ACTION_IMAGE_CAPTURE等拍摄意图（含EXTRA_OUTPUT）自动附加隐式URI授权，并配套StrictMode.detectImplicitUriPermissionGrant供提前审计。这彻底封堵了历史上同机恶意App通过抢注分享或假相机Intent接收器、借系统自动附带的隐式URI权限窃取受害者身份证/合同照片与私有文件的经典攻击面。

## 2. 端侧四阶段交互链

1. 受害者在金融或办公App内点击“拍照上传身份证”或“分享对账单”，宿主App通过ACTION_IMAGE_CAPTURE或ACTION_SEND发起Intent → 2. 早期版本系统会自动为EXTRA_OUTPUT/EXTRA_STREAM附加隐式URI权限，使抢注该Intent的恶意侧载App得以趁机窃读敏感原图或私有目录文件 → 3. Android 18默认切断隐式URI自动授权，强制要求发送方显式精准授予最小URI权限 → 4. 端侧SG应排查非相机/非社交类侧载App异常注册ACTION_IMAGE_CAPTURE或全类型ACTION_SEND接收器以截胡跨应用文件流的行为

## 3. 核心要点提炼

> Android 18停止为ACTION_SEND与ACTION_IMAGE_CAPTURE自动添加隐式URI权限授予，封堵恶意接收器借跨应用分享与拍照意图窃取敏感文件。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应高危标记非系统相机、非主流IM类侧载应用在清单中抢注ACTION_IMAGE_CAPTURE或宽泛ACTION_SEND Intent Filter的异常截流行为。

## 5. 一手验证来源

- [Release notes (Android 18) - Android Developers](https://developer.android.com/about/versions/18/release-notes)
