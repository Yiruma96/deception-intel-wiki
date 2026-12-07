# [事件] 孟加拉国家CERT发布GoldFactory与GoldPickaxe e-KYC威胁通告（2026-07）：仿16家政金品牌、纯黑遮罩与假指纹弹窗及activity-alias权限收割

- **追踪批次**：`Hop-161A`
- **涉及地区**：南亚/东南亚（孟加拉、印尼、泰国等）
- **披露/更新时间**：2026-07
- **§0 准入自检**：孟加拉国家计算机应急响应团队BGD e-GOV CIRT 2026-07-21官方通告剖析GoldFactory/GoldPickaxe针对国家级e-KYC与数字身份系统的Android攻击：单次行动仿冒16+政金品牌（如Coretax、印尼部委App），使用极简加壳Dropper规避静态扫描，借com.go.Permissions activity-alias收割权限，并部署纯黑遮罩、假系统更新与假指纹生物弹窗（A1+A5+A6）。

## 1. 机制与诱骗面综述

依据BGD e-GOV CIRT 2026年7月21日发布的官方安全通告《GoldFactory / GoldPickaxe - Biometric-Stealing Mobile Banking Trojan Targeting e-KYC & Digital Identity Systems》：GoldFactory威胁集群在2026年7月活跃行动中保持日均约15起感染、单案平均损失达1,700美元，单轮即仿冒超过16家高信任度政府税务（如Coretax）与金融品牌（历史上曾仿冒泰国20余家政务及公共事业App）。其技术与诱骗特征高度隐蔽：一阶段Dropper刻意剥离重型恶意代码、将核心逻辑加密封存至运行时解密；界面交互层通过仿冒印尼部委等政务App触发`com.go.Permissions` `activity-alias`集中收割无障碍、MediaProjection、相机、短信与通讯录权限，并在操作期间叠加纯黑屏遮罩、假系统更新进度页与**假指纹识别（Fake Biometric Prompt）弹窗**套取生物信息与身份凭据。

## 2. 端侧四阶段交互链

1. 攻击者以税务申报（Coretax）或部委数字身份核验为诱饵，诱导受害者侧载安装刻意剥离恶意特征的极简加壳Dropper → 2. 运行时解密核心载荷后，仿冒政务界面引导点击触发`com.go.Permissions` `activity-alias`收割无障碍、投屏、相机与短信权限 → 3. 随后弹出高仿真假指纹认证框、假系统更新页或纯黑屏遮罩，一边套取用户生物与身份凭据，一边掩盖后台自动化操作 → 4. 攻击者窃取受害者e-KYC数字身份与金融凭据，直接接管网银账户造成平均每案1,700美元的资金损失

## 3. 核心要点提炼

> 极简运行时解密Dropper + `activity-alias`集中权限收割 + 假指纹/纯黑屏/假更新三类叠加层，已成为针对国家级e-KYC与数字政务用户的标配高危诱导链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应对侧载仿冒政务/税务类App且使用`activity-alias`跳转批量申请“无障碍+MediaProjection+相机+短信”的组合直接阻断；HSDR需拦截非系统进程绘制的仿指纹弹窗与纯黑屏遮罩；3B Agent应对任何非官方应用商店下载的“政务/税务核验App”强制弹出红色仿冒风险警示。

## 5. 一手验证来源

- [GoldFactory / GoldPickaxe - Biometric-Stealing Mobile Banking Trojan Targeting e-KYC & Digital Identity Systems - BGD e-GOV CIRT](https://www.cirt.gov.bd/advisories/goldfactory-goldpickaxe-trojan)
