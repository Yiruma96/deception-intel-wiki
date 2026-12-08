# [事件] Android PixPirate借WhatsApp传播与无障碍防卸载劫持（IBM）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A1/A3 PixPirate 借 WhatsApp 社交裂变传播与无障碍防卸载阻断  
> **漏洞/事件标识**：`IBM Trusteer — PixPirate WhatsApp Propagation` ｜ **公开日期**：2024-06-01 ｜ **采集批次**：`Hop 234A`（`v9.4.0`）

## 1. 核心机制与权限边界绕过分析
IBM Trusteer 追踪 **PixPirate** 扩张至印度的新变种：借助已获批的 Android 无障碍权限自动接管受害者 WhatsApp 向联系人批量群发钓鱼安装链接，同时内置防卸载拦截与自动欺诈执行（ATS）模块，锁死系统设置卸载界面以维持持久化控制。

## 2. 界面诱骗与交互利用面（§0）
借熟人 WhatsApp 账号发送“快递/账单/优惠”钓鱼链接极大提升信任度，获权后利用无障碍自动返回阻止用户卸载。

## 3. 端侧行为序列
1. 受害者轻信熟人 WhatsApp 发来的钓鱼链接，侧载安装 PixPirate 并开启无障碍权限。
2. 恶意服务自动操作 WhatsApp 界面向联系人列表继续扩散钓鱼消息，并拦截短信与输入。
3. 当受害者察觉异常进入系统设置尝试卸载或关闭无障碍时，恶意服务自动点击返回键阻断操作。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 依托被控熟人 WhatsApp 发出的“查看附件/账单”消息完成信任穿透与侧载诱导。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止无障碍服务自动操作即时通讯软件发送外部链接及阻断系统设置中的卸载/停用交互。 |
| **HSDR（端侧检测响应）** | 监测无障碍服务在后台自动化驱动 WhatsApp 发送批量外链消息并拦截系统应用卸载页面。 |
| **page-tagger（界面识别）** | 对聊天窗口内熟人突发的非常规 APK 直链下载与仿冒账单页面进行前置风险警示。 |
| **3B Agent（端侧智能体）** | 检测到无障碍服务干预卸载流程或自动化操控聊天软件群发消息时立即撤销其权限。 |

## 6. 一手来源与溯源证据
- [IBM SecurityIntelligence — What's Up India? PixPirate Is Back and Spreading via WhatsApp](https://securityintelligence.com/posts/pixpirate-back-spreading-via-whatsapp/)
