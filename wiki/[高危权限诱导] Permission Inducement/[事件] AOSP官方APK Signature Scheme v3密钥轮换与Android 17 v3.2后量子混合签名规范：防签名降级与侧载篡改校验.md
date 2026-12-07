# [事件] AOSP官方APK Signature Scheme v3密钥轮换与Android 17 v3.2后量子混合签名规范：防签名降级与侧载篡改校验

- **追踪批次**：`Hop-157A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档APK Signature Scheme v3与v3.2（2026-12-01更新）详述了v3的proof-of-rotation密钥轮换谱系校验（ID 0xf05368c0）与Android 17（API 37）新增的v3.2古典+后量子混合签名防剥离/防降级机制，直接锁定侧载重打包仿冒App与“假官方更新覆盖安装”诱骗的底层签名破绽。

## 1. 机制与诱骗面综述

综合AOSP官方《APK Signature Scheme v3》与《APK Signature Scheme v3.2》规范（2026-12-01更新）：APK签名方案v3（签名块ID `0xf05368c0`）在v2基础上引入`proof-of-rotation`结构，以链式签名证明新旧签名证书的合法轮换谱系，Android 13+的`PackageManager.checkSignatures`已原生支持识别轮换血统；面向Android 17（API 37），AOSP进一步推出APK Signature Scheme v3.2，采用古典密码（RSA/ECDSA）与后量子密码（PQC）混合签名体系，并在签名块中嵌入防剥离与防降级校验属性，阻止攻击者通过剥除高版本签名块将APK降级回弱校验路径。在野A2侧载与受限设置绕过攻击中，攻击者常将正版银行/政务/通讯App拆包注入无障碍木马并以自签证书重打包，随后以“官方紧急安全更新/证书升级需先卸载旧版或开启允许未知来源”的话术诱导受害者手动覆盖或替换安装。

## 2. 端侧四阶段交互链

1. 攻击者通过短信、仿冒官网或即时通讯群分发篡改重打包的仿冒APK，界面文案宣称“官方证书升级，需手动下载安装最新安全包” → 2. 由于重打包APK无法伪造正版应用的v3 `proof-of-rotation`合法轮换链或Android 17 v3.2混合签名谱系，系统安装器拒绝直接覆盖正版App并报签名冲突 → 3. 恶意下载页或引导客服随即弹出图文教程，诱导受害者“先卸载旧版正版App、在设置中开启允许安装未知应用，再安装新包并放行受限设置” → 4. 受害者按诱导卸载正版并完成侧载安装后，重打包木马以同名同图标接管入口并展开无障碍与通知监听诱导

## 3. 核心要点提炼

> AOSP v3 `proof-of-rotation`与Android 17 v3.2后量子混合签名从密码学上封死了伪造官方更新覆盖安装的路径，迫使攻击者必然暴露出“诱导先卸载旧版+侧载安装”的社工破绽。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在APK安装前校验目标包名与已装/官方指纹库的v3轮换谱系及v3.2签名完整性，对同包名但签名谱系断裂的侧载包直接标记高危仿冒；page-tagger与3B Agent应对下载页、聊天引导或弹窗中出现“签名冲突请先卸载原版再安装”“开启允许未知来源并放行受限设置”等典型A2绕过话术实施强阻断。

## 5. 一手验证来源

- [APK Signature Scheme v3 | Android Open Source Project](https://source.android.com/docs/security/features/apksigning/v3)
- [APK Signature Scheme v3.2 | Android Open Source Project](https://source.android.com/docs/security/features/apksigning/v3-2)
