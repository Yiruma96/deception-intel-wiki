# [事件] Apple官方ClearPasscodeCommand指令规范：流氓MDM远端清空锁屏密码并连带禁用硬件Data Protection保护

- **追踪批次**：`Hop-153B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档ClearPasscodeCommand明确MDM服务端可远程清空受管设备锁屏密码，结合Apple官方警示此举不仅使设备无密可进且会连带禁用硬件Data Protection加密保护，构成物理窃密与流氓MDM协同接管的极高危原语。

## 1. 机制与诱骗面综述

Apple Developer官方《ClearPasscodeCommand》赋予MDM服务端向受管设备下发远端清除锁屏密码的最高级权限（需配合入网时设备回传的UnlockToken使用）。正如Apple在《Managing passcodes》中所警示的，一旦ClearPasscodeCommand生效，设备锁屏密码即被剥离，不仅允许任何接触设备的人无密直接解锁，更会同步禁用依托锁屏口令保护的硬件Data Protection加密层。这使得流氓MDM描述文件诱导不再局限于线上勒索，更可直接沦为针对企业高管或敏感人员的物理设备无密解锁窃密跳板。

## 2. 端侧四阶段交互链

1. 攻击者此前通过社工手段诱骗目标在设备上安装了含Device Lock/Passcode管理权限的流氓MDM描述文件，并提前收割了设备回传的UnlockToken → 2. 在物理接触目标设备或实施定向窃密窗口期，攻击者后台下发ClearPasscodeCommand一键清空设备锁屏密码 → 3. 设备锁屏防线与Data Protection保护同步失效，攻击者得以直接无密解锁导出本地敏感聊天、照片与企业机密 → 4. 端侧防线必须在MDM描述文件安装前夕明确拦截任何未知来源且申请Passcode清除/解锁权限的配置

## 3. 核心要点提炼

> ClearPasscodeCommand可借UnlockToken远端清空设备锁屏密码并连带禁用Data Protection，使流氓MDM成为物理无密窃密的极高危跳板。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应将包含Passcode清除与Device Lock权限的未知MDM描述文件列为最高危红线拦截，杜绝非本人所属企业获取UnlockToken与清密权。

## 5. 一手验证来源

- [ClearPasscodeCommand | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/clearpasscodecommand)
