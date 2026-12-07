# [事件] Cleafy披露Klopatra土耳其背景安卓银行木马（2025-09）：主攻西意超千台终端、启动强索无障碍服务实现全屏监控与远程接管

- **追踪批次**：`Hop-161A`
- **涉及地区**：欧洲（西班牙、意大利）/ 土耳其
- **披露/更新时间**：2025-09
- **§0 准入自检**：Cleafy 2025-09-30威胁报告披露源自土耳其黑产生态的高级Android银行木马Klopatra（2025年8月下旬起集中攻击西班牙与意大利银行用户，已感染超1,000台设备），启动瞬间即索取多项权限并将Android无障碍服务作为核心突破口以实现整屏监控与远程接管（A1）。

## 1. 机制与诱骗面综述

依据Cleafy 2025年9月30日发布的《Klopatra: exposing a new Android banking trojan operation with roots in Turkey》研究报告：Klopatra由具备土耳其背景的活跃犯罪团伙运营，自2025年8月底起大规模针对西班牙与意大利移动银行用户，短期内即攻陷超过1,000台Android终端。该木马在完成侧载安装后的首屏引导中立即发起密集权限请求，并将**Android无障碍服务（Accessibility Services）**作为决定成败的核心开关——一旦受害者按界面提示启用无障碍服务，Klopatra即刻获得近乎无限制的整机控制权，可实时监控屏幕所有输入与账户信息、在后台模拟用户点击并静默完成金融盗刷。

## 2. 端侧四阶段交互链

1. 攻击者通过仿冒本地应用或钓鱼下载页向西班牙与意大利Android用户投递Klopatra恶意APK，诱导开启未知来源完成侧载 → 2. 应用首次启动即展示密集权限引导页，重点引导受害者跳转系统设置启用Android无障碍服务 → 3. 受害者按提示勾选启用后，Klopatra立即开启全屏内容监控，实时捕获银行登录账号、密码、交易确认信息与屏幕状态 → 4. 恶意服务借无障碍模拟点击绕过用户常规交互感知，直接在受害者设备上执行远程金融接管与资金转移

## 3. 核心要点提炼

> Klopatra以侧载首屏强索无障碍服务作为核心单一支点，短时间内即在欧洲两地攻陷超千台设备，再次验证阻断“非辅具新装App首屏诱导开启无障碍”的决定性价值。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需对非官方商店侧载且首次启动即密集拉起无障碍服务设置页的新装APK实施强阻断；page-tagger与3B Agent应识别引导用户开启无障碍服务的图文指引并向用户明示“开启后对方可读取全部屏幕内容并代操作网银”；金融侧应结合无障碍活跃信号拦截高风险转账。

## 5. 一手验证来源

- [Klopatra: exposing a new Android banking trojan operation with roots in Turkey - Cleafy](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
