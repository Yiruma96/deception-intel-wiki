---
title: "[事件] Android SurfaceView与视图无障碍敏感数据隔离（ACCESSIBILITY_DATA_SENSITIVE_YES与isAccessibilityTool校验边界）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-144A"
ui_self_check: "Android官方视图与SurfaceView无障碍敏感数据属性规范明确仅当无障碍服务具备isAccessibilityTool=true资质时才可访问标记ACCESSIBILITY_DATA_SENSITIVE_YES的金融/密码敏感视图，成为遏制非辅具木马借无障碍窃屏的核心防线。"
---

# [事件] Android SurfaceView与视图无障碍敏感数据隔离（ACCESSIBILITY_DATA_SENSITIVE_YES与isAccessibilityTool校验边界）

## 0. §四.4 界面诱骗一句话自检
> Android官方视图与SurfaceView无障碍敏感数据属性规范明确仅当无障碍服务具备isAccessibilityTool=true资质时才可访问标记ACCESSIBILITY_DATA_SENSITIVE_YES的金融/密码敏感视图，成为遏制非辅具木马借无障碍窃屏的核心防线。

## 1. 事件摘要与核心载体
Android Developers官方《SurfaceView / View Accessibility API》规范引入了面向金融、支付与隐私界面的细粒度无障碍节点隔离机制（ACCESSIBILITY_DATA_SENSITIVE_YES / AUTO / NO）：当银行App或系统认证界面将密码键盘、转账金额、助记词或生物识别视图标记为ACCESSIBILITY_DATA_SENSITIVE_YES后，Android系统仅允许在应用商店通过严格审核并声明isAccessibilityTool=true的合法残障辅助工具访问这些敏感节点与事件，直接屏蔽未获辅具认证的侧载恶意无障碍服务读取。该机制迫使新一代银行木马从“纯无障碍节点抓取”升级为“无障碍+MediaProjection截屏/OCR”复合窃取链。

## 2. 端侧交互行为链（4 阶段）
1. 银行与加密钱包App对交易密码输入、助记词展示与确认按钮设置ACCESSIBILITY_DATA_SENSITIVE_YES属性 → 2. 侧载银行木马虽成功诱获普通无障碍服务权限，但因缺乏isAccessibilityTool=true官方辅具背书，读取敏感视图节点时遭到系统屏蔽 → 3. 攻击者随即追加诱导MediaProjection录屏或触发无障碍截屏API对画面执行OCR识别，甚至诱骗用户安装伪装为残障辅具的恶意上架应用 → 4. 端侧防线应将“非辅具无障碍服务在读取金融视图受阻后立刻发起截屏/录屏请求”判定为高置信度复合窃密行为

## 3. 权威披露核心信号与界面诱骗机制
> Android通过ACCESSIBILITY_DATA_SENSITIVE_YES与isAccessibilityTool双校验阻断非辅具类恶意无障碍服务直接读取金融敏感视图。

## 4. 3B Agent 端侧防御与检测要点
金融与钱包类App应对所有密码、验证码、助记词与转账确认视图显式启用ACCESSIBILITY_DATA_SENSITIVE_YES；端侧HSDR需联动监测普通无障碍应用在金融页触发MediaProjection或截屏API的绕过企图。

## 5. 权威一手信源
- [SurfaceView | API reference - Android Developers](https://developer.android.com/reference/kotlin/android/view/SurfaceView)
