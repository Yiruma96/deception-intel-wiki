# [事件] Zimperium扩线追踪PlayPraetors安卓MaaS木马（2025-08）：假Google Play页分发与覆盖全球3039款应用无障碍实时盗刷

- **追踪批次**：`Hop-162A`
- **涉及地区**：全球（葡萄牙、西班牙、法国、摩洛哥、秘鲁、中国香港）
- **披露/更新时间**：2025-08
- **§0 准入自检**：Zimperium 2025-08-04扩线追踪报告针对PlayPraetors大型中文背景MaaS安卓RAT行动（三个月感染11,000+设备、周增约2,000台）新增挖掘116个关联样本并锁定全球3,039款目标应用，完整还原假Google Play页面诱导侧载、滥用无障碍服务实现实时观屏与多语种金融叠加层ODF盗刷链（A1+A2+A5+A6）。

## 1. 机制与诱骗面综述

依据Zimperium 2025年8月4日发布的《Extended Rapid Response: Zimperium Expands Detection of PlayPraetors Android RAT Campaign》扩线情报：PlayPraetors采用高度工业化的多代理（Affiliate）SaaS面板运作，在不足三个月内感染全球超11,000台Android终端（欧洲占比58%，集中于葡、西、法，同时覆盖摩洛哥、秘鲁与香港）。攻击者搭建高仿真Google Play商店钓鱼页诱导受害者侧载恶意APK，随后利用无障碍服务获取实时观屏、通信录、短信与MFA验证码控制权，并向全球近200家主力银行/加密钱包（Zimperium扩线识别总计3,039款被瞄准目标应用）动态投放多语言叠加层，直接在受害者真机上执行实时端侧欺诈（ODF）。

## 2. 端侧四阶段交互链

1. 受害者点击钓鱼广告或短信链接进入高仿真Google Play商店下载页，按指引开启未知来源完成侧载安装 → 2. 恶意应用启动后以“开启系统服务/完成商店校验”为由，引导用户在设置中启用Android无障碍服务 → 3. 授权成功后，运营商面板即刻获得受害者屏幕实时视图与MFA/短信监控权，并按地区自动匹配目标金融App → 4. 受害者打开网银或钱包时，木马弹出对应语言悬浮窗套取凭据并借无障碍实时操作完成大额资金转出

## 3. 核心要点提炼

> PlayPraetors通过“假Play商店页批量分发 + 无障碍全权实时观屏 + 3,039款应用动态目标池”实现了跨语种、工业化规模的A1/A5/A6联合作战。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在下载与安装环节识别高仿Google Play钓鱼下载域名与非Play签名的侧载包；HSDR需拦截新装侧载应用获取无障碍权限后高频抓取多款金融App包名并动态拉取远端WebView覆盖层的行为；3B Agent应对浏览器内冒充Google Play安装按钮触发APK下载的场景直接阻断。

## 5. 一手验证来源

- [Extended Rapid Response: Zimperium Expands Detection of PlayPraetors Android RAT Campaign - Zimperium](https://zimperium.com/blog/extended-rapid-response)
