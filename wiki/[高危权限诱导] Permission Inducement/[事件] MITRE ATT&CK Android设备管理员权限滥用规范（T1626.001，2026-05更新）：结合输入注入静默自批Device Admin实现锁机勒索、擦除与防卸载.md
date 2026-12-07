# [事件] MITRE ATT&CK Android设备管理员权限滥用规范（T1626.001，2026-05更新）：结合输入注入静默自批Device Admin实现锁机勒索、擦除与防卸载

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新移动子技术规范T1626.001（Device Administrator Permissions）明确Android设备管理器虽须运行时系统弹窗批准，但木马（AbstractEmu、Crocodilus、Exobot、Red Alert 2.0、XLoader等）常结合输入注入实现零交互自批，进而篡改锁屏密码勒索、恢复出厂毁证、禁用相机与阻断卸载（A3）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Abuse Elevation Control Mechanism: Device Administrator Permissions (T1626.001)》（2026年5月12日更新）：Android设备管理API原本面向企业安全策略，要求用户在运行时系统确认框中明确批准所申请的操作清单。但在野木马（涵盖AbstractEmu、Asacub、Crocodilus、Exobot、GPlayed、Hornbill、Red Alert 2.0、Sunbird与XLoader等）既通过恐吓/假安全中心话术诱骗用户点击“激活此设备管理应用”，更频繁在已获无障碍权限后配合输入注入（Input Injection）自动点击“激活”按钮实现免用户交互静默提权；一旦激活，攻击者即可重设锁屏密码实施勒索（Endpoint DoS）、远程恢复出厂擦除证据或彻底封死常规卸载入口。

## 2. 端侧四阶段交互链

1. 恶意App以“手机防盗保护/系统深度清理”名义请求激活Android设备管理器，或在骗取无障碍服务后静默拉起设备管理员激活系统页 → 2. 面对系统罗列“重设密码/擦除数据/锁定屏幕”的警告页，木马或用悬浮遮罩伪装按钮文案，或借无障碍输入注入毫秒级代点“激活” → 3. 激活Device Admin后，常规应用卸载按钮变灰失效，受害者无法轻易移除木马 → 4. 攻击者借此长期持久化窃密，或在暴露后远程修改锁屏密码勒索或强制恢复出厂毁灭取证痕迹

## 3. 核心要点提炼

> 无障碍输入注入静默代点Device Admin激活框，使A1与A3合并为“一键锁死卸载+随时可勒索擦机”的高危持久化组合。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需在系统`DeviceAdminAdd`激活确认页面强制拦截任何非人类硬件触摸（即无障碍注入）与覆盖遮罩，并对非合规EMM签名的消费级App申请`BIND_DEVICE_ADMIN`发出高危红牌提示；3B Agent需明示激活后对方可远程锁机与阻止卸载。

## 5. 一手验证来源

- [Abuse Elevation Control Mechanism: Device Administrator Permissions, Sub-technique T1626.001 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1626/001/)
