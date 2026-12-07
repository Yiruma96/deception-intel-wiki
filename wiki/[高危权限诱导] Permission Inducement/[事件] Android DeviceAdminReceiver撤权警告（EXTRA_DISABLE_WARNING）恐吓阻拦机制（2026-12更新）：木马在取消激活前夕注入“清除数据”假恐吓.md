---
title: "[事件] Android DeviceAdminReceiver撤权警告（EXTRA_DISABLE_WARNING）恐吓阻拦机制（2026-12更新）：木马在取消激活前夕注入“清除数据”假恐吓"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-150A"
ui_self_check: "2026年12月4日更新的Android DeviceAdminReceiver API文档明确设备管理员可在收到ACTION_DEVICE_ADMIN_DISABLE_REQUESTED回调时通过EXTRA_DISABLE_WARNING向系统确认窗注入任意自定义文本，被勒索/银行木马高频用于恐吓用户放弃取消激活。"
---

# [事件] Android DeviceAdminReceiver撤权警告（EXTRA_DISABLE_WARNING）恐吓阻拦机制（2026-12更新）：木马在取消激活前夕注入“清除数据”假恐吓

## 0. §四.4 界面诱骗一句话自检
> 2026年12月4日更新的Android DeviceAdminReceiver API文档明确设备管理员可在收到ACTION_DEVICE_ADMIN_DISABLE_REQUESTED回调时通过EXTRA_DISABLE_WARNING向系统确认窗注入任意自定义文本，被勒索/银行木马高频用于恐吓用户放弃取消激活。

## 1. 事件摘要与核心载体
Android Developers官方《DeviceAdminReceiver API Reference》（2026年12月4日更新）揭示了一个常被恶意软件用于阻挠用户自救的原生交互钩子：当受害者察觉异常并进入系统设置试图取消激活恶意设备管理员时，系统在真正解除权限之前会向该应用的DeviceAdminReceiver发送ACTION_DEVICE_ADMIN_DISABLE_REQUESTED广播，并允许恶意应用在返回Intent中设置EXTRA_DISABLE_WARNING自定义警告字符串展示在系统原生确认对话框中。众多Android勒索与银行木马借此注入高仿系统红字恐吓：“警告：停用此安全服务将立即恢复出厂设置并永久格式化所有照片与银行数据！”，成功吓退受害者点击取消。

## 2. 端侧交互行为链（4 阶段）
1. 受害者发觉此前被诱骗激活的恶意App异常，进入“设置 > 安全 > 设备管理应用”尝试点击“停用此设备管理应用” → 2. 系统在撤权前触发ACTION_DEVICE_ADMIN_DISABLE_REQUESTED回调，恶意DeviceAdminReceiver立即返回伪造恐吓文案填充EXTRA_DISABLE_WARNING → 3. 系统原生确认窗随即赫然显示“停用将清空整机数据/触发手机锁死”，受害者误以为是Android系统官方警告而被迫点“取消” → 4. 端侧防线与安全助手应向用户揭示该段文字源自待卸载应用自身而非系统，并识别含“格式化/清空数据/锁死”字样的恶意EXTRA_DISABLE_WARNING

## 3. 权威披露核心信号与界面诱骗机制
> DeviceAdminReceiver允许应用在撤权前借EXTRA_DISABLE_WARNING向系统对话框注入任意文本，成为银行与勒索木马恐吓阻挠用户取消设备管理员的经典伎俩。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应静态扫描DeviceAdminReceiver.onDisableRequested()中是否硬编码“格式化/清空照片/恢复出厂/锁死”等恐吓文案，并归类为高危防卸载勒索特征。

## 5. 权威一手信源
- [DeviceAdminReceiver | API reference - Android Developers](https://developer.android.com/reference/android/app/admin/DeviceAdminReceiver)
