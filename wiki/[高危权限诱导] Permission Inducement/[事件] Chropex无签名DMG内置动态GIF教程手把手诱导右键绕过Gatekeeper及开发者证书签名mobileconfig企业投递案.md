---
title: "[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（季度检出逾2156次）"
date: "2022-09"
hop: "Hop-101B"
ui_self_check: "Mac用户挂载未签名的Chropex磁盘映像后，窗口背景直接循环播放一段动态GIF小动画手把手演示“按住Control右键点击图标选择打开”以绕过Gatekeeper未知开发者拦截，同类社工亦利用security cms签名mobileconfig诱导企业员工双击导入策略。"
---

# [事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案

## 0. §四.4 界面诱骗一句话自检
> Mac用户挂载未签名的Chropex磁盘映像后，窗口背景直接循环播放一段动态GIF小动画手把手演示“按住Control右键点击图标选择打开”以绕过Gatekeeper未知开发者拦截，同类社工亦利用security cms签名mobileconfig诱导企业员工双击导入策略。

## 1. 事件摘要与核心载体
企业Mac安全研究与Malwarebytes总监Thomas Reed实测统计披露两类直接利用用户界面拆穿macOS安全边界的高频社工诱导范式：其一，季度检出达`2,156`次的`Chropex`无签名恶意DMG安装器彻底放弃购买开发者证书公证，而是在挂载弹出的Finder窗口内嵌循环播放的动态`GIF`演示动画，极其直观地引导目标用户对未签名图标执行“右键点击 → 选择Open（打开） → 在二次确认框点Open”从而触发Gatekeeper用户级手动豁免（User Override）；其二，攻击者利用`security cms -S -N`以普通开发者证书对自定义XML生成的`profile.mobileconfig`进行签名消除“未签名”红字警告，配合钓鱼邮件操作指引诱导企业Mac用户在系统设置中手动批准安装恶意配置描述文件。

## 2. 端侧交互行为链（4 阶段）
1. 通过下载站或钓鱼邮件向Mac用户投递完全无签名的`Chropex` DMG映像或经`security cms -N`开发者证书签名的`.mobileconfig`附件 → 2. 用户挂载DMG后看到窗口内置动态GIF逐帧演示“右键点击应用图标 → 点击打开”规避双击弹出的Gatekeeper阻断框（或看到带绿色已验证签名的描述文件） → 3. 用户按动态图像指引手动执行Gatekeeper User Override豁免或在系统设置Profiles面板输入密码确认安装描述文件 → 4. 未公证恶意载荷突破quarantine防线落地执行，或恶意配置描述文件持久篡改浏览器扩展与企业安全策略

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes统计与企业红蓝对抗研究证实，短短三个月内检出2,156次的Chropex无签名macOS安装器在DMG内直接嵌入动态GIF指导用户右键点击绕过Gatekeeper，而利用security cms -N签名的.mobileconfig描述文件则结合钓鱼操作说明诱导用户手动安装。

## 4. 3B Agent 端侧防御与检测要点
通过企业MDM策略禁用普通员工账户的Gatekeeper右键手动覆盖权（`DisableGatekeeperOverrides`），并在端侧SG + page-tagger扫描DMG背景图/GIF帧中的`Right-click > Open`视觉引导模板及非企业CA签名的外部`.mobileconfig`导入行为。

## 5. 权威一手信源
- [Jumping Over the Gate: Detecting Chropex Animated-GIF Gatekeeper User Override & Signed .mobileconfig Social Engineering - Medium](https://antman1p-30185.medium.com/jumping-over-the-gate-da555c075208)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_PyStealer_68MB_LZFSE_Bloated_DMG_a7cdc156|macOS PyStealer（Objective-See 68.2MB bvxn LZFSE 压缩膨胀型 Python 窃密 DMG 实样）]]（`a7cdc1565197`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_Minimalist_48KB_Start_DMG_Dropper_202601_013c6bba|macOS Start.dmg（2026-01 极限压缩 48KB 无签名微型 DMG 加载器实样）]]（`013c6bba0399`，`macOS`，永久落盘验证）
